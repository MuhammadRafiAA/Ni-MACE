# Local Development Environment Audit

**Audit type:** Read-only local inspection. No software, settings, environment variables, PATH entries, virtual environments, or existing files were changed.

## 1. Executive Summary

- **Overall readiness:** **PARTIALLY READY** for general Python work; **not ready** for the portfolio as a whole.
- **OS/architecture:** Windows 11 Home Single Language, build 26300, 64-bit.
- **Primary Python installations:** 3 (3.12.10, 3.13.2, 3.15.0). Additional application-embedded runtimes were also detected.
- **Required Python package names importable somewhere:** 9 of 15. However, they are split across unrelated application runtimes; no primary development Python has the full stack.
- **Major blockers:** scientific packages are absent from the primary Python environments; `control`, `pytest`, and `cocotb` are unavailable; Icarus Verilog, GTKWave, Verilator, and Yosys are not detected; the default Python is 3.15, which may have compatibility limitations with scientific wheels.
- **Project 1:** Not ready to run immediately, but the laptop is suitable after creating an isolated Python environment and installing dependencies.
- **Project 2:** Not ready; the complete digital simulation toolchain is missing.

## 2. System Information

| Item | Result |
|---|---|
| Operating system | Microsoft Windows 11 Home Single Language |
| OS version/build | 10.0.26300 / build 26300 |
| Architecture | 64-bit / x64 |
| Available shells | Windows PowerShell 5.1, CMD, `bash.exe` (Git/Windows-provided), WSL command present; `pwsh` not detected |
| CPU | Intel Core i3-1005G1 @ 1.20 GHz |
| CPU cores/threads | 2 cores / 4 logical processors |
| Installed visible RAM | Approximately 7.75 GiB |
| Free RAM at audit | Approximately 1.39 GiB |
| Main development drive | C: — approximately 81.84 GB free |
| Other detected drive | D: — approximately 910.91 GB free |

The available C: space is adequate for the initial Python work, but the low free RAM may make MATLAB, Jupyter, large simulations, or visualization-heavy workloads slow. The D: drive has substantially more capacity if project data is deliberately placed there later.

## 3. Programming Languages and Runtimes

| Software | Status | Version | Executable Path | Notes |
|---|---|---:|---|---|
| Python (default `python`) | Installed / PATH | 3.15.0 | `C:\Python315\python.exe` | Default PATH interpreter; only pip is installed. 3.15 may not yet be the safest choice for all scientific packages. |
| Python Launcher | Installed / PATH | Supports 3.12, 3.13, 3.15 | `C:\Windows\py.exe` | `py -3.12` is the launcher default selection. |
| pip for Python 3.15 | Installed / PATH | 26.2.1 | `C:\Python315\Scripts\pip.exe` | Associated with Python 3.15. |
| pip for Python 3.12 | Installed, not default | 25.0.1 | `<user profile>\AppData\Local\Programs\Python\Python312\Scripts\pip.exe` | Use with the matching interpreter, not bare `pip`. |
| pip for Python 3.13 | Installed, not default | 25.0.1 | `<user profile>\AppData\Local\Programs\Python\Python313\Scripts\pip.exe` | Jupyter packages are installed here. |
| Conda/Miniconda/Anaconda | Not detected | — | — | No `conda` command found and no standard installation detected. |
| Git | Installed / PATH | 2.56.0.windows.4 | `C:\Program Files\Git\cmd\git.exe` | Suitable for local repository management. Current workspace is not a Git repository. |
| Node.js | Installed / PATH | 24.22.0 | `C:\Program Files\nodejs\node.exe` | Optional for these projects. `npm` did not return a usable version in this audit. |
| MSVC C/C++ compiler | Installed, not PATH | 19.50.35728.0 | `C:\Program Files\Microsoft Visual Studio\18\Community\VC\Tools\MSVC\14.50.35717\bin\Hostx64\x64\cl.exe` | Visual Studio compiler exists but is not configured in this shell PATH. |
| MinGW GCC/G++ | Installed, not PATH | Not reported by file metadata | `C:\Program Files\CodeBlocks\MinGW\bin\gcc.exe` / `g++.exe` | Files exist; commands are not PATH-accessible. |
| Java | Installed / PATH | Not captured by `java -version` | `C:\Program Files\Common Files\Oracle\Java\javapath\java.exe` | Optional; version command produced no usable version output. |

## 4. Python Installations

### Primary PATH/launcher installations

| Python | pip association | Environment assessment |
|---|---|---|
| 3.15.0 — `C:\Python315\python.exe` | `C:\Python315\Scripts\pip.exe` | Default `python`; pip only; no audited portfolio packages importable. |
| 3.12.10 — `<user profile>\AppData\Local\Programs\Python\Python312\python.exe` | Matching `Python312\Scripts\pip.exe` | `py`-selectable; pip only; no audited portfolio packages importable. |
| 3.13.2 — `<user profile>\AppData\Local\Programs\Python\Python313\python.exe` | Matching `Python313\Scripts\pip.exe` | JupyterLab, Notebook, and ipykernel installed; scientific/control/test packages absent. |

### Application-embedded runtimes

The following were discoverable but should not be used as portfolio environments because they belong to other applications:

- Agisoft Metashape: Python 3.8.11
- CodeBlocks: Python 2.7.9
- OriginLab Origin 2021: Python 3.8.3 (runtime could not fully initialize independently)
- PostgreSQL pgAdmin 4: Python 3.13.9
- QGIS 3.44.2: Python 3.12.11
- Proteus 8 Professional: Python 3.9.10

These runtimes create potential confusion if their `python.exe` or packages are used accidentally. The CodeBlocks Python 2.7 runtime is incompatible with the portfolio. `venv` support was confirmed as available from Python 3.12, but no virtual environment was created.

## 5. Python Dependencies

Package checks were performed against the three primary interpreters and the discoverable embedded runtimes. “Installed (embedded)” means importable only in an application-owned runtime, not in a normal portfolio environment.

| Package | Required For | Status | Version | Environment | Notes |
|---|---|---|---:|---|---|
| numpy | 1, 2, 3, 4 | Installed (embedded) | 1.26.4 / 1.22.2 | QGIS / Proteus | Missing from primary Pythons. |
| scipy | 1, 3, 4 | Installed (embedded) | 1.13.0 / 1.8.0 | QGIS / Proteus | Missing from primary Pythons. |
| sympy | 1, 3, 4 | Missing | — | All audited environments | Not importable. |
| matplotlib | 1, 2, 3, 4 | Installed (embedded) | 3.10.0 | QGIS | Missing from primary Pythons. |
| pandas | 1, 3, 4 | Installed (embedded) | 2.2.2 | QGIS | Missing from primary Pythons. |
| jupyterlab | 1, 3, 4 | Installed | 4.3.5 | Python 3.13 | Not installed in Python 3.12 or 3.15. |
| notebook | 1, 3, 4 | Installed | 7.3.2 | Python 3.13 | Same isolated-environment concern. |
| ipykernel | 1, 3, 4 | Installed | 6.29.5 | Python 3.13 and Metashape embedded | No kernel was added or changed by this audit. |
| control (python-control) | 1, 4 | Missing | — | All audited environments | Major Project 1/4 blocker. |
| slycot | 1 (optional acceleration) | Missing | — | All audited environments | Not required for basic work, useful for some control algorithms. |
| statsmodels | 4 | Missing | — | All audited environments | Project 4 requirement. |
| plotly | 3 | Installed (embedded) | 5.20.0 | QGIS | Missing from primary Pythons. |
| pint | 3 | Missing | — | All audited environments | Project 3 requirement. |
| pytest | 1, 2 | Missing | — | All audited environments | Testing blocker. |
| cocotb | 2 | Missing | — | All audited environments | FPGA verification blocker. |

Importability, not just package metadata, was checked. No package installation was attempted.

## 6. FPGA and Digital Simulation Tools

| Tool | Status | Version | PATH Accessible | Notes |
|---|---|---:|---|---|
| Icarus Verilog (`iverilog`) | Not detected | — | No | Required for the planned open-source HDL simulation path. |
| Verilog runtime (`vvp`) | Not detected | — | No | Required with Icarus Verilog. |
| GTKWave | Not detected | — | No | Required for waveform viewing. |
| Verilator | Not detected | — | No | Alternative/high-performance simulator. |
| Yosys | Not detected | — | No | Optional synthesis/formal tool, useful for FPGA-oriented work. |
| cocotb | Missing | — | N/A | Python package absent in all audited environments. |
| Simulator integrations | Cannot verify | — | — | No simulator executable was found, so integration cannot be verified. |

No user HDL project was compiled or simulated.

## 7. Engineering Software

| Software | Status | Version | Importance |
|---|---|---:|---|
| MATLAB | Installed | R2024b / 24.2.0.2651190 | Optional for Project 4; not required for the initial Python workflow. |
| Simulink | Cannot verify | — | Optional; MATLAB presence alone does not prove the Simulink license/toolbox is available. |
| GNU Octave | Not detected | — | Optional alternative to MATLAB. |
| OpenFOAM | Not detected | — | Optional advanced Project 3 tool. |
| ParaView | Not detected | — | Optional visualization tool, mainly for OpenFOAM workflows. |
| JSBSim | Not detected | — | Optional advanced Project 4 flight-dynamics library. |

## 8. Development Tools

- **Visual Studio Code:** Installed, version 1.148.0, command available. Detected extensions were Figma, Google Antigravity, CMake Tools, C/C++ DevTools, C/C++, C/C++ Extension Pack, and C/C++ Themes. No Python, Jupyter, Verilog/SystemVerilog, or Git-specific VS Code extension was detected in the extension list.
- **Git:** Installed and PATH-accessible. Git identity is not fully configured (name/email pair was not both present), a credential helper is configured, and the current workspace is not a Git repository. No credentials or token values were printed.
- **GitHub CLI (`gh`):** Not detected.
- **JupyterLab:** Installed through Python 3.13, version 4.3.5; command is PATH-accessible through the Python 3.13 installation.
- **Jupyter Notebook:** Installed through Python 3.13, version 7.3.2.
- **Jupyter kernel:** A `python3` kernel points to Python 3.13. No kernel configuration was changed.

## 9. Compatibility and Potential Conflicts

1. **Default-version risk:** bare `python` selects Python 3.15. Scientific packages and binary extensions may lag a newly released Python version; Python 3.12 is the conservative choice for a reproducible scientific environment.
2. **Package fragmentation:** Jupyter is in Python 3.13, while NumPy/SciPy/Matplotlib/pandas/Plotly are only importable in the QGIS embedded runtime. They are not available together in a primary Python environment.
3. **Embedded-runtime risk:** QGIS, Proteus, Metashape, pgAdmin, Origin, and CodeBlocks Python installations should not be mixed into a portfolio environment or added to PATH.
4. **Python 2.7 runtime:** The CodeBlocks runtime is obsolete and incompatible with current project dependencies.
5. **Compiler PATH:** MSVC and MinGW files exist but are not available as commands in the current shell. Some Python packages may need a compiler or compatible wheel during installation.
6. **Memory:** approximately 1.39 GiB was free at audit time. Close unnecessary applications before installing/building large scientific or FPGA toolchains.
7. **Git setup:** local Git use is available, but configure a non-sensitive author name and email before creating commits. Authentication details were not inspected or exposed.

## 10. Project Readiness Assessment

| Project | Readiness | Missing Requirements | Blockers |
|---|---|---|---|
| Project 1 — Dynamic System Modeling | NOT READY | NumPy, SciPy, SymPy, Matplotlib, pandas, python-control, pytest, Jupyter in one environment | No usable complete Python stack; `control` and `pytest` absent. |
| Project 2 — FPGA Digital Control | NOT READY | Icarus Verilog, vvp, GTKWave, Verilator, cocotb, NumPy, Matplotlib, pytest | No simulator/waveform toolchain and no cocotb/test stack. |
| Project 3 — Aerodynamic Performance | PARTIALLY READY | Dedicated NumPy/SciPy/SymPy/Matplotlib/pandas/Plotly/Pint/Jupyter environment | Some libraries exist only in QGIS; SymPy and Pint absent. OpenFOAM/ParaView are optional and missing. |
| Project 4 — Atmospheric Disturbance | PARTIALLY READY | Dedicated NumPy/SciPy/Matplotlib/pandas/SymPy/python-control/statsmodels/Jupyter environment | Jupyter exists separately, but control, statsmodels, SymPy, and core stack are not combined. MATLAB is available but optional. |

## 11. Recommended Installation Plan

This is a plan only; no installation was performed.

### 1. Dynamic System Modeling

**Already installed:** Python 3.12, pip, Python Launcher, Jupyter components in a separate Python 3.13 installation, Git, VS Code.

**Missing but required:** NumPy, SciPy, SymPy, Matplotlib, pandas, python-control, pytest, JupyterLab, Notebook, and ipykernel in one dedicated environment.

**Exact next steps (run manually, after reviewing):**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install numpy scipy sympy matplotlib pandas control pytest jupyterlab notebook ipykernel
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -c "import numpy, scipy, sympy, matplotlib, pandas, control, pytest; print('Project 1 imports OK')"
.\.venv\Scripts\jupyter.exe lab
```

The commands above intentionally use Python 3.12 explicitly and do not rely on the default Python 3.15. If this workspace is not intended to contain a virtual environment, use a separate project directory instead; the audit did not create one.

### 2. FPGA Digital Control

- Install Icarus Verilog (`iverilog` and `vvp`), GTKWave, Verilator, and cocotb in a controlled order.
- Add/verify their executable paths only through the chosen development setup.
- Add NumPy, Matplotlib, pytest, and cocotb to the Project 2 Python environment.
- Keep Yosys optional until synthesis/formal tasks are needed.

### 3. Aerodynamic Performance

- Reuse a compatible isolated Python strategy, then add Plotly and Pint to the scientific stack.
- Add OpenFOAM and ParaView only if the research scope expands to CFD; neither is needed for the initial analytical simulator.

### 4. Atmospheric Disturbance

- Add python-control and statsmodels to the scientific environment, then validate Jupyter kernel selection.
- MATLAB is already installed and can wait until MATLAB/Simulink-specific comparisons are desired.
- JSBSim can wait until an external flight-dynamics model is needed.

### Potential conflicts to resolve first

- Do not use bare `pip` or the QGIS/Proteus/other embedded Python interpreters for portfolio packages.
- Select Python 3.12 explicitly for the initial environment.
- Keep the Python 3.15 default unchanged unless a later, separate decision is made; do not mix its site-packages with Python 3.12/3.13.
- Account for low free RAM and prefer the D: drive for large datasets if appropriate.

## 12. Final Checklist

- [ ] Use Python 3.12 explicitly for Project 1.
- [ ] Create an isolated Project 1 environment only when ready to install.
- [ ] Install and validate the Project 1 scientific/control/test/Jupyter packages.
- [ ] Add the VS Code Python and Jupyter extensions if VS Code integration is desired.
- [ ] Configure Git author identity without exposing credentials.
- [ ] Install FPGA simulators and cocotb only when beginning Project 2.
- [ ] Add Pint/Plotly for Project 3; defer OpenFOAM/ParaView.
- [ ] Add statsmodels/python-control for Project 4; defer JSBSim and Simulink unless needed.
- [ ] Recheck disk space and free RAM before large installations or simulations.
