"""Safe discovery helpers.

ZIP mode is safe to run while the historical serial JSON reader is active.
JSON mode uses one producer and bounded worker queues, but must not be started
while another reader owns the same large source file.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import queue
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from io import StringIO
from pathlib import Path

from ase.io import read

ROOT = Path(__file__).resolve().parents[2]
DOWNLOADS = Path(r"C:\Users\Asus\Downloads")
OUT = ROOT / "final_work" / "data_discovery"
SHARDS = OUT / "parallel_zip_shards"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def inspect_zip(path_text: str) -> dict:
    path = Path(path_text)
    members = []
    ni_records = []
    with zipfile.ZipFile(path) as zf:
        for info in zf.infolist():
            member = {"name": info.filename, "size_bytes": info.file_size}
            members.append(member)
            if info.is_dir():
                continue
            raw = zf.read(info)
            if info.filename.lower().endswith(".jsonl"):
                for line_no, line in enumerate(raw.splitlines(), 1):
                    try:
                        rec = json.loads(line)
                        sites = rec.get("structure", {}).get("sites", [])
                        symbols = [
                            (s.get("species") or [{}])[0].get("element", "")
                            for s in sites
                        ]
                        if symbols and set(symbols) == {"Ni"}:
                            ni_records.append(
                                {
                                    "member": info.filename,
                                    "line": line_no,
                                    "config_id": rec.get("config_id", ""),
                                    "mp_id": rec.get("mp_id", ""),
                                    "n_atoms": len(sites),
                                }
                            )
                    except Exception as exc:
                        member.setdefault("parse_errors", []).append(str(exc))
            elif info.filename.lower().endswith(".extxyz"):
                try:
                    atoms_list = read(StringIO(raw.decode("utf-8")), index=":")
                    for atoms in atoms_list:
                        if set(atoms.get_chemical_symbols()) == {"Ni"}:
                            ni_records.append(
                                {
                                    "member": info.filename,
                                    "config_id": atoms.info.get("config_id", ""),
                                    "mp_id": atoms.info.get("mp_id", ""),
                                    "n_atoms": len(atoms),
                                }
                            )
                except Exception as exc:
                    member["parse_errors"] = [str(exc)]
    shard = SHARDS / (path.stem + ".json")
    shard.parent.mkdir(parents=True, exist_ok=True)
    result = {
        "artifact": str(path),
        "size_bytes": path.stat().st_size,
        "sha256": sha256(path),
        "members": members,
        "ni_records": ni_records,
        "checked_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    shard.write_text(json.dumps(result, indent=2), encoding="utf-8")
    return {"artifact": str(path), "shard": str(shard), "member_count": len(members), "ni_count": len(ni_records)}


def run_zip(max_workers: int) -> None:
    paths = sorted(DOWNLOADS.glob("MPtrj_dataset*.zip"))
    mace = DOWNLOADS / "MACE_Ni_Training_Artifacts.zip"
    if mace.exists():
        paths.append(mace)
    # Bounded by CPU/RAM measurements; do not launch one process per expected archive.
    workers = max(1, min(max_workers, os.cpu_count() or 1, len(paths)))
    progress = OUT / "parallel_zip_progress.csv"
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(inspect_zip, str(path)): path for path in paths}
        for future in as_completed(futures):
            path = futures[future]
            try:
                result = future.result()
                result["status"] = "complete"
            except Exception as exc:
                result = {"artifact": str(path), "status": "error", "error": repr(exc)}
            rows.append(result)
            with progress.open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=sorted({k for row in rows for k in row}))
                writer.writeheader()
                writer.writerows(rows)
            print(json.dumps(result), flush=True)
    print(json.dumps({"workers": workers, "completed": len(rows), "progress": str(progress)}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zip-only", action="store_true")
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    if not args.zip_only:
        raise SystemExit("JSON mode is intentionally not enabled in this safe helper; use the documented single-producer runner only after the existing reader exits.")
    run_zip(args.workers)


if __name__ == "__main__":
    main()
