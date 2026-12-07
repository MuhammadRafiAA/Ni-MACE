# Missing, mismatched, and unresolved experiment evidence

## Direct notebook coverage

The original notebook hash audited is `5583dee21dbb4142db2c8cf8ce8f38302f5fbe855cf556f4323861d1a34a0180`. All 187 cells were parsed and inspected read-only. The cell audit has 187 rows. Eight cells contain captured errors (16, 18, 24, 31, 66, 70, 81, 106); cell 164 is the only unexecuted code cell.

## Items omitted or incomplete in the previous audit

1. **Small actual training was omitted/incomplete in the previous chronology.** Cells 89 and 90 show a REF-label dry-run followed by an actual 5-epoch run. Cell 90 output records epoch-3 checkpoint loading/export and test results. The local project does not contain the named `ni_mace_experiment_ref` artifacts, so the result is notebook-verified but locally unverified.
2. **Intermediate GroupShuffleSplit was omitted.** Cell 149 generated 51/1/44 with groups `[mp-10257, mp-1094136, mp-23]` train, `mp-1246134` validation, and `[mp-1008728, mp-1014111]` test. It was not trained and was superseded by cell 151.
3. **The acquisition interruption is more specific than â€œexploration.â€** Cell 106 raised `KeyboardInterrupt` while writing/filtering `Ni_5000`; cell 107 subsequently completed a separate/continued extraction to `Ni_5000.jsonl`.
4. **Package changes are explicit.** Cell 2 installed `mace-torch ase`; cells 53â€“54 force-reinstalled `requests==2.32.4` and `pymatgen-core<2026.12`/no-deps requests. Cell 163 contains another `pip install -q plotly ase mace-torch`. These are historical notebook actions, not rerun by this audit.

## Local artifact mismatches

- The notebook's small-run paths (`ni_mace_experiment`, `ni_mace_experiment_ref`) and the cell-149 intermediate split are not present in the current local inventory. Their results are retained as notebook evidence and marked locally unverified.
- The baseline artifacts, final group-v2 artifacts, logs, results, and final `training_v2` split are present locally and match the notebook names/configuration recorded in cells 141, 151â€“155.
- Notebook cell 153 lists additional Colab files including small-run models and compiled models; only the baseline and group-v2 families are currently found locally.

## Evidence boundary

The external MACE archive `C:\Users\Asus\Downloads\MACE_Ni_Training_Artifacts.zip` was inspected by ZIP directory listing only (size 11,298,060 bytes; SHA-256 `604f2ad58bf85e52b9de45957fc88632181f3161f579c2f43bf7afb2ac37171f`); it contains no `ni_mace_experiment_ref` small-run files. The six `MPtrj_dataset...zip` archives contain dataset/audit/split families, including `Ni_5000.jsonl` and `training_v2`, but no small-run model family. No missing artifact is reconstructed, copied, or inferred. No notebook cell was executed. No claim is made that the current local folder contains the complete historical Colab filesystem.


