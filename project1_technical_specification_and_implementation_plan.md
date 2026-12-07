# BRIN Aerospace Research Portfolio
## Project 1 — Technical Specification and Implementation Plan

**Acuan utama:** BRIN Aerospace Research Portfolio — Research Scope Baseline  
**Project:** Dynamic System Modeling & PID Controller Performance Analysis under Parameter Uncertainty  
**Prioritas:** 1  
**Target runtime:** Python 3.12.10  
**Workspace yang direncanakan:** `D:\BRIN-Aerospace-Portfolio\project01-dynamic-system-pid`  
**Computing mode:** Local-first, Cloud-supplementary

> Dokumen ini hanya spesifikasi dan rencana. Tidak ada software, PATH, environment variable, konfigurasi sistem, atau proyek yang diubah.

## 1. Perbandingan Baseline dengan Environment Audit

### 1.1 Project 1

| Kebutuhan baseline | Hasil audit laptop | Penilaian |
|---|---|---|
| Python 3.12 | Python 3.12.10 tersedia melalui `py` | Tersedia |
| NumPy, SciPy, SymPy | Tidak importable pada Python 3.12 utama | Wajib, belum tersedia |
| Matplotlib, pandas | Tidak importable pada Python 3.12 utama | Wajib, belum tersedia |
| python-control (`control`) | Tidak terdeteksi | Wajib, belum tersedia |
| pytest | Tidak terdeteksi | Wajib, belum tersedia |
| JupyterLab/ipykernel | Tersedia pada Python 3.13, bukan Python 3.12 | Perlu tersedia pada target environment |
| Git | 2.56.0.windows.4, PATH-accessible | Tersedia |
| VS Code | 1.148.0, tersedia | Tersedia; extension Python/Jupyter belum terdeteksi |
| RAM | Sekitar 8 GB; sekitar 1.39 GB bebas saat audit | Cukup dengan eksperimen ringan |
| Storage | C: 81.84 GB bebas; D: 910.91 GB bebas | Gunakan D: |

**Kesimpulan:** laptop memiliki fondasi runtime dan storage yang sesuai, tetapi Project 1 **belum siap operasional** karena dependency belum tersedia dalam satu environment Python 3.12.10.

Jangan menggunakan Python 3.15 sebagai runtime project meskipun menjadi default `python`. Jangan menggunakan runtime embedded QGIS, Proteus, Metashape, pgAdmin, Origin, atau CodeBlocks; package di dalamnya tidak membentuk environment penelitian yang reproducible.

### 1.2 Kesesuaian empat proyek

| Proyek | Status saat audit | Kebutuhan utama yang masih kurang | Urutan baseline |
|---|---|---|---:|
| Project 1 — Dynamic System Modeling & PID | Belum siap operasional; fondasi lokal memadai | Scientific/control/test stack pada Python 3.12 | 1 |
| Project 2 — Fixed-Point Digital PID Verilog | Tidak siap | Icarus Verilog, `vvp`, GTKWave, Verilator, cocotb | 2 |
| Project 3 — Airfoil Aerodynamics | Sebagian siap | Environment terpadu, SymPy, Pint | 3 |
| Project 4 — Dryden Turbulence | Sebagian siap | Environment terpadu, `control`, statsmodels, SymPy | 4 |

Urutan prioritas tidak diubah. Tidak ada dependency Project 2–4 yang diperlukan untuk memulai Project 1.

## 2. Tujuan dan Pertanyaan Penelitian

### Tujuan

Membangun simulator software-only yang mengukur pengaruh ketidakpastian massa, damping, dan stiffness terhadap respons sistem orde dua serta kinerja PID nominal.

### Pertanyaan penelitian

1. Bagaimana variasi `m`, `c`, dan `k` mengubah dinamika sistem?
2. Bagaimana variasi tersebut memengaruhi overshoot, settling time, dan steady-state error?
3. Seberapa sensitif PID terhadap variasi parameter plant?
4. Pada rentang variasi apa controller nominal mengalami degradasi yang tidak dapat diterima?

### Keluaran

- Formulasi matematis, asumsi, dan batasan.
- Plant open-loop/closed-loop dan implementasi PID.
- Simulasi nominal serta eksperimen parameter uncertainty.
- Plot respons, sensitivity, dan perbandingan kinerja.
- Perbandingan analitik versus numerik.
- Unit tests, validation tests, dan convergence test.
- Technical report dengan provenance dan metadata eksperimen.

## 3. Ruang Lingkup dan Batasan

### Termasuk

- Plant generic mass-spring-damper linear satu derajat kebebasan.
- Input step dan tracking reference yang terdokumentasi.
- PID continuous-form yang disimulasikan secara numerik.
- Variasi independen dan kombinasi `m`, `c`, dan `k`.
- Respons waktu, error tracking, dan control effort.
- Local-first execution serta Colab sebagai supplementary.

### Tidak termasuk tahap awal

- Model aircraft, rocket, UAV, atau kendaraan operasional.
- Klaim validasi kendaraan nyata.
- Formal proof of robust stability.
- Model sensor/actuator/delay realistis, HIL, hardware, atau FPGA.
- Optimisasi controller otomatis sebagai deliverable pertama.

## 4. Model Matematis

Model baseline:

\[
m\ddot{x}(t)+c\dot{x}(t)+kx(t)=F(t)
\]

Dengan state `z = [x, v]ᵀ`, `v = x_dot`:

\[
\dot{x}=v, \qquad \dot{v}=\frac{F-cv-kx}{m}
\]

\[
\dot{z}=Az+BF,
\quad A=\begin{bmatrix}0&1\\-k/m&-c/m\end{bmatrix},
\quad B=\begin{bmatrix}0\\1/m\end{bmatrix}
\]

Output posisi:

\[
y=Cz,\quad C=[1\ 0],\quad D=0
\]

Transfer function:

\[
G(s)=\frac{X(s)}{F(s)}=\frac{1}{ms^2+cs+k}
\]

PID:

\[
e(t)=r(t)-y(t)
\]

\[
u(t)=K_p e(t)+K_i\int_0^t e(\tau)d\tau+K_d\frac{de(t)}{dt}
\]

Implementasi numerik harus mendokumentasikan timestep, derivative terhadap error atau measurement, integral state, dan kebijakan saturation/anti-windup. Anti-windup bukan fitur wajib tahap pertama.

**Konvensi:** satuan SI; `m > 0`, `c >= 0`, `k > 0`; reference, initial state, solver method, tolerance, dan timestep wajib disimpan sebagai metadata.

## 5. Parameter Uncertainty

Nilai nominal harus berada di satu configuration file. Contoh sintetik awal untuk ditinjau:

```text
m_nominal = 1.0 kg
c_nominal = 0.8 N*s/m
k_nominal = 4.0 N/m
```

Eksperimen OAT awal:

- `m`, `c`, dan `k`: 80%, 90%, 100%, 110%, 120% dari nominal.
- Setelah pipeline tervalidasi, full factorial kecil: `5 x 5 x 5 = 125` kombinasi.
- Simpan ringkasan metrik dan hanya time-series representatif; jangan memuat semua array besar sekaligus.

Sampling acak adalah tahap lanjutan. Setiap run wajib menyimpan seed, jumlah sampel, distribusi, bounds, gains, solver, timestep, dan status valid/failed. Hasil simulasi tidak boleh disebut formal robust-stability proof.

## 6. Metode Numerik dan Rancangan Simulasi

### Solver

1. Bangun RHS state-space plant.
2. Integrasikan dengan `scipy.integrate.solve_ivp` dan `t_eval` eksplisit.
3. Mulai dengan solver non-stiff yang sesuai, catat method aktual.
4. Bandingkan refinement timestep/output grid.
5. Bandingkan `RK45` dengan solver/reference alternatif bila diperlukan.

### Nominal workflow

1. Validasi konfigurasi dan unit.
2. Bangun `A, B, C, D`.
3. Hitung pole, natural frequency, dan damping ratio.
4. Jalankan open-loop response.
5. Tetapkan serta dokumentasikan PID gains dan metode tuning.
6. Jalankan closed-loop response.
7. Hitung metrik, simpan metadata, dan export plot.

### Uncertainty workflow

1. Generate parameter set yang valid.
2. Jalankan controller nominal pada setiap plant variant.
3. Pisahkan solver failure dan invalid parameter dari hasil sukses.
4. Hitung metrik secara incremental.
5. Export summary CSV dan worst-case table.
6. Buat sensitivity/degradation plots.

### RAM-aware execution

- Batch kecil dan eksekusi serial.
- Simpan metrik incremental, bukan seluruh time-series sweep.
- Tutup figure setelah export; jangan membuka ratusan plot.
- Gunakan notebook untuk eksplorasi saja; pipeline utama berupa modul/script.
- Gunakan D: untuk source, data, result, dan figures.
- Jalankan simulasi berat saat aplikasi lain ditutup.

## 7. Metrik Evaluasi

### Wajib

- Rise time, peak time, overshoot.
- Settling time dengan band eksplisit 2% dan/atau 5%.
- Steady-state error dan maximum absolute error.
- IAE; ISE atau ITAE bila relevan.
- Peak dan RMS control effort.
- Solver status dan jumlah evaluasi RHS.

Jika respons tidak masuk settling band hingga akhir horizon, laporkan `not settled`, bukan nilai akhir. Setiap metrik menyimpan horizon, reference amplitude, initial state, timestep, dan tolerance. Degradasi terhadap nominal dihitung absolut dan relatif bila nominal tidak nol.

## 8. Struktur Kode

```text
D:\BRIN-Aerospace-Portfolio\
└── project01-dynamic-system-pid\
    ├── README.md
    ├── LICENSE
    ├── pyproject.toml
    ├── requirements-project1.txt
    ├── .gitignore
    ├── src\project1_pid\
    │   ├── __init__.py
    │   ├── config.py
    │   ├── models.py
    │   ├── pid.py
    │   ├── simulation.py
    │   ├── metrics.py
    │   ├── uncertainty.py
    │   ├── validation.py
    │   └── plotting.py
    ├── tests\
    │   ├── test_models.py
    │   ├── test_pid.py
    │   ├── test_metrics.py
    │   ├── test_uncertainty.py
    │   └── test_validation.py
    ├── notebooks\
    ├── experiments\configs\
    ├── experiments\results\
    ├── data\raw\
    ├── data\processed\
    ├── figures\
    └── reports\
```

| Modul | Tanggung jawab |
|---|---|
| `config.py` | Nominal values, units, gains, solver settings, seed |
| `models.py` | RHS, state-space, transfer-function helpers |
| `pid.py` | PID state/update dan opsi anti-windup tahap lanjut |
| `simulation.py` | Solver adapter dan orchestration |
| `metrics.py` | Time-response dan control-effort metrics |
| `uncertainty.py` | Grid/sampling, validation, metadata |
| `validation.py` | Analitik, reference, convergence checks |
| `plotting.py` | Plot tanpa simulasi tersembunyi |
| `tests/` | Fast, deterministic unit dan regression tests |

## 9. Rencana Validasi dan Acceptance Criteria

### Validasi matematis

- Matriks dan tanda `A/B` diverifikasi.
- Pole transfer function cocok dengan eigenvalue `A`.
- Natural frequency dan damping ratio diverifikasi.
- Satu atau lebih konfigurasi dibandingkan dengan solusi analitik orde dua.

### Validasi numerik

- Convergence test dengan refinement timestep/output grid.
- Perbandingan solver/reference.
- Tolerance dan solver status tercatat.
- Seed sama menghasilkan summary yang sama dalam tolerance numerik.

### Validasi software

- Test derivative plant, PID error/integral/derivative, parameter validation, dan metrik respons sintetis.
- Test invalid parameters, solver failure, extreme-but-valid parameters, dan nominal regression.

### Gate penerimaan

Project 1 siap untuk uncertainty experiment bila:

1. Semua dependency wajib importable pada Python 3.12.10 target environment.
2. Nominal open-loop dan closed-loop berjalan tanpa error.
3. Kasus analitik dan numerik cocok dalam tolerance terdokumentasi.
4. Metrik utama stabil pada convergence test.
5. Unit/validation tests lulus.
6. Run dapat diulang dari repository dengan metadata lengkap.

## 10. Dependency Plan Python 3.12.10

### Wajib

| Dependency | Peran | Hasil audit |
|---|---|---|
| Python 3.12.10 | Runtime | Tersedia melalui `py`; belum ada environment Project 1 |
| pip | Package management | Tersedia dan harus dipanggil melalui interpreter target |
| NumPy | Arrays/numerics | Belum importable pada Python 3.12 |
| SciPy | ODE integration | Belum importable pada Python 3.12 |
| SymPy | Symbolic/reference validation | Belum importable |
| Matplotlib | Visualization | Belum importable |
| pandas | Results tables | Belum importable |
| python-control | Control representation/analysis | Belum terdeteksi |
| pytest | Tests | Belum terdeteksi |
| JupyterLab | Notebook workflow | Hanya ada pada Python 3.13 |
| ipykernel | Target Jupyter kernel | Belum tersedia pada target |

### Opsional

- `notebook` jika classic Notebook diperlukan.
- `slycot` untuk algoritma/akselerasi kontrol tertentu.
- `tqdm` untuk progress sweep.
- `ruff`/`black` untuk quality tooling.

### Tahap lanjutan

- Colab untuk sweep lebih besar ketika RAM lokal tidak cukup.
- GitHub Actions untuk regression tests.
- Benchmark kontrol dengan provenance jelas.
- Formal robustness analysis setelah deterministic pipeline tervalidasi.

Dependency versi sebaiknya dipin setelah environment Python 3.12.10 tervalidasi. Jangan mengambil package dari QGIS/Proteus atau runtime embedded lainnya.

## 11. Prosedur Instalasi untuk Review Saja

Perintah berikut **belum dijalankan** dan hanya merupakan rencana yang harus diperiksa sebelum instalasi:

```powershell
Set-Location D:\BRIN-Aerospace-Portfolio\project01-dynamic-system-pid
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install numpy scipy sympy matplotlib pandas control pytest jupyterlab ipykernel
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -c "import numpy, scipy, sympy, matplotlib, pandas, control, pytest, jupyterlab, ipykernel; print('Project 1 dependencies import successfully')"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ipykernel install --user --name project1-py312 --display-name "Project 1 (Python 3.12)"
```

Perintah tersebut akan membuat atau mengubah filesystem dan user Jupyter configuration bila dijalankan. Dokumen ini tidak menjalankannya. Jika workspace final tidak boleh berisi `.venv`, gunakan lokasi environment terpisah setelah keputusan eksplisit.

## 12. Rencana Implementasi Bertahap

### Tahap 0 — Review

- Setujui dokumen, lokasi D:, Python 3.12.10, dependency, dan parameter sintetik.
- Tetapkan nama repository dan aturan penyimpanan results.
- Tidak ada instalasi sebelum target environment disetujui.

### Tahap 1 — Environment dan skeleton

- Buat environment Python 3.12 khusus Project 1.
- Install dependency wajib.
- Validasi version, import, `pip check`, lalu buat package skeleton dan tests.

**Gate:** semua dependency wajib importable pada interpreter yang sama.

### Tahap 2 — Nominal model

- Implementasikan RHS/state-space.
- Uji matriks dan dimensi.
- Jalankan open-loop response.
- Validasi pole/eigenvalue dan kasus analitik.

**Gate:** mathematical validation lulus.

### Tahap 3 — PID closed loop

- Implementasikan PID dengan state eksplisit.
- Dokumentasikan gains dan metode tuning.
- Tambahkan closed-loop metrics dan tests.

**Gate:** baseline reproducible dan test lulus.

### Tahap 4 — Uncertainty

- Jalankan OAT, lalu full factorial kecil.
- Simpan ringkasan incremental.
- Buat sensitivity dan degradation analysis.

**Gate:** metadata lengkap dan failed runs terpisah.

### Tahap 5 — Reporting

- Convergence checks, review threshold, export figures, technical report.
- Pastikan hasil dapat diulang pada Python 3.12.10.

### Tahap 6 — Cloud supplement

- Jalankan subset yang sama di Colab hanya jika perlu.
- Catat runtime/package versions Colab.
- Local repository tetap menjadi source of truth.

## 13. Metadata dan Reproducibility

Setiap run wajib mencatat:

```text
run_id, timestamp_utc, git_commit, python_version, package_versions,
parameter_m, parameter_c, parameter_k,
Kp, Ki, Kd, reference, initial_state,
simulation_horizon, output_timestep, solver_method, rtol, atol,
random_seed, result_status, metrics
```

Hasil sintetik, hasil analitik, dan data publik harus diberi label berbeda. Data sekunder di project masa depan wajib memiliki author/institution, title, year, DOI/URL, conditions, variables, units, license, dan preprocessing record.

## 14. Risiko dan Mitigasi

| Risiko | Mitigasi |
|---|---|
| Python 3.15 terpakai tidak sengaja | Gunakan `py -3.12` atau interpreter `.venv` eksplisit |
| Package terpecah antar-runtime | Jalankan import/test dengan interpreter target yang sama |
| RAM rendah | Batch kecil, serial, incremental summary, D: untuk data |
| PID tuning tidak reproducible | Simpan method, gains, objective, dan baseline |
| Settling time ambigu | Tetapkan band, horizon, dan `not settled` rule |
| Solver failure tersembunyi | Simpan status; jangan hitung failure sebagai sukses |
| Generic model dianggap vehicle model | Pertahankan disclaimer dan batasan baseline |
| Cloud-only workflow | Local repository sebagai source of truth |

## 15. Checklist Sebelum Instalasi

- [ ] Baseline BRIN dan urutan prioritas disetujui.
- [ ] Scope tetap generic second-order system.
- [ ] Python 3.12.10 dikunci sebagai target.
- [ ] Workspace Drive D disetujui.
- [ ] Dependency wajib dan opsional dipisahkan.
- [ ] Runtime embedded tidak akan digunakan.
- [ ] Satuan, nominal parameters, uncertainty bounds, dan metrik disetujui.
- [ ] RAM-aware experiment plan disetujui.
- [ ] Struktur repository dan metadata disetujui.
- [ ] Prosedur instalasi ditinjau sebelum dijalankan.
- [ ] Project 2, 3, dan 4 tetap menunggu sesuai urutan baseline.
