# Setup Guide

This guide prepares the project to run on a different machine without local-path edits.

## 1. Requirements

- OpenFOAM (recommended: Linux or WSL on Windows)
- Python 3.9+
- Git
- (Optional) LaTeX if you want to compile the report

## 2. Clone

```bash
git clone <your-repo-url>
cd Multicore
```

## 3. OpenFOAM environment

### Linux / WSL

Install OpenFOAM and source its environment:

```bash
source /opt/openfoam*/etc/bashrc
foamVersion
```

If `foamVersion` prints a version, setup is valid.

### Windows note

OpenFOAM should be run in WSL for best compatibility. You can still use PowerShell for Git/doc work.

## 4. Python environment

From repo root:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/WSL/macOS
pip install -r requirements.txt
```

PowerShell activation:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 5. Run a case

Pick any folder in `cases/`, then run inside it.

```bash
cd cases/tpu_case_mesh4
./Allrun
```

Parallel run (if `Allrun_par` exists):

```bash
./Allrun_par
```

Clean intermediate artifacts:

```bash
./Allclean
```

## 6. Windows helper

From repo root:

```powershell
./tools/run_case.ps1 -CaseDir cases/tpu_case_mesh4 -Parallel
```

## 7. Report build (optional)

```bash
cd report
pdflatex main.tex
bibtex main    # only if bibliography is enabled in your local build chain
pdflatex main.tex
pdflatex main.tex
```

## 8. Portability checklist

Before pushing:

- No absolute paths (`C:\Users\...`, `/home/<name>/...`) in scripts/docs.
- Scripts refer to relative paths only.
- Large generated files are ignored unless intentionally versioned.
- Case instructions are executable from case directories as-is.
