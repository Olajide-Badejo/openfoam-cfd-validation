# CFD Validation of Wind Pressure on a High-Rise Building

This repository contains a reproducible OpenFOAM-based Computational Wind Engineering study that compares RANS turbulence models against Tokyo Polytechnic University (TPU) wind-tunnel data for building model `T114_4` at `30°` wind incidence.

## Why this repo exists

The project answers two practical questions:

1. How do `k-epsilon`, `realizable k-epsilon`, and `k-omega SST` compare for mean pressure prediction on a tall bluff body?
2. How much mesh refinement is useful before cost increases more than accuracy?

It includes simulation cases, processed reference data, analysis outputs, and a full report.

## At a glance

- Domain: isolated high-rise building, TPU benchmark geometry.
- Solvers/workflow: OpenFOAM (`blockMesh`, `snappyHexMesh`, `simpleFoam`, `decomposePar`, `reconstructPar`).
- Validation basis: face-averaged and tap-level pressure metrics against TPU data.
- Outputs: convergence plots, Cp comparisons, contour/streamline figures, and report figures.

## Visual highlights

Streamlines around the tower-body at 30° wind incidence:

![Inclined streamlines](report/figures/Streamlines_inclined.png)

Top-view streamlines:

![Top streamlines](report/figures/Streamlines_top.png)

CFD mean pressure coefficient contour:

![CFD mean Cp contour](report/figures/Fig_CFD_MEAN.png)

## Results gallery

| Flow field | Surface pressure |
|---|---|
| [![Inclined streamlines](report/figures/Streamlines_inclined.png)](report/figures/Streamlines_inclined.png) | [![CFD mean Cp](report/figures/Fig_CFD_MEAN.png)](report/figures/Fig_CFD_MEAN.png) |
| *Inclined streamlines around the building* | *Mean pressure-coefficient contour from CFD* |

| Validation and diagnostics | Wind direction context |
|---|---|
| [![CFD vs WT mean](report/figures/Fig_CFD_vs_WT_MEAN_komega.png)](report/figures/Fig_CFD_vs_WT_MEAN_komega.png) | [![Wind direction](report/figures/Wind_direction.png)](report/figures/Wind_direction.png) |
| *CFD vs TPU wind-tunnel comparison (\(k\)-\(\omega\) SST)* | *Incident wind direction used for the case setup* |

## Repository structure

```text
.
|-- cases/                  # OpenFOAM cases (multiple models and mesh levels)
|-- data/                   # Shared input/reference notes and tabular data
|-- docs/                   # Extra technical documentation
|-- report/                 # Final manuscript (LaTeX) and final figures
|-- README.md
|-- SETUP.md
|-- METHODOLOGY.md
|-- REFERENCES.md
|-- CONTRIBUTING.md
|-- CODE_OF_CONDUCT.md
`-- LICENSE
```

Inside each case folder (for example `cases/tpu_case_mesh4/`):

```text
0/            constant/      system/
Allrun        Allrun_par     Allclean
log.*         postProcessing/ (if results are present)
processor*/   (if decomposed parallel results are present)
Scripts/      (case-level analysis scripts in some cases)
```

## Quick start (new machine)

1. Clone the repo.
2. Install OpenFOAM and Python dependencies (see `SETUP.md`).
3. Choose a case.
4. Run from inside that case.

Example:

```bash
cd cases/tpu_case_mesh4
chmod +x Allrun Allclean || true
./Allrun
```

Windows/PowerShell (WSL recommended for OpenFOAM runtime):

```powershell
Set-Location cases\tpu_case_mesh4
bash ./Allrun
```

## Portable execution helper

A helper is provided for Windows users:

```powershell
./tools/run_case.ps1 -CaseDir cases/tpu_case_mesh4 -Parallel
```

This script only uses relative paths, so it works after moving/cloning the repo to a different PC.

## Reproducibility notes

- Avoid hardcoded absolute paths in new scripts.
- Run scripts from repo root or from the target case directory.
- Keep generated heavy files out of Git unless they are key final deliverables.

## Main deliverables

- Report source: `report/main.tex`
- Final report PDF (if present): `report/cfd_validation_report.pdf`
- Figures used in report: `report/figures/`
- Case-level logs and post-processing outputs: under each folder in `cases/`

## Tech stack

- OpenFOAM
- Python (NumPy, Pandas, Matplotlib, SciPy, h5py)
- LaTeX (report)

## License

MIT License. See `LICENSE`.

## For recruiters / reviewers

This repository demonstrates:

- End-to-end CFD workflow ownership (pre-processing, solving, validation, reporting)
- reproducible simulation case management
- quantitative model comparison and mesh-sensitivity analysis
- technical documentation quality suitable for engineering review



