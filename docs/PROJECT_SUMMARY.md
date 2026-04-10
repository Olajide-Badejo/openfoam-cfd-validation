# Project Summary

## One-line summary

Validation-focused OpenFOAM study of wind-induced pressure coefficients on a high-rise building, comparing multiple RANS turbulence closures against TPU benchmark data.

## Scope

- Three turbulence-model families (`k-epsilon`, realizable `k-epsilon`, `k-omega` variants)
- Multiple mesh levels per model for sensitivity and convergence behavior
- Validation against pressure tap and face-level benchmark measurements
- Reporting pipeline with publication-style figures and LaTeX manuscript

## Engineering value

- Demonstrates practical CFD workflow ownership end-to-end
- Shows model/mesh tradeoff decisions supported by quantitative evidence
- Includes reproducible case artifacts and run scripts for review

## Deliverables

- OpenFOAM cases: `cases/`
- Shared data and notes: `data/`
- Final report and figures: `report/`
- Setup and contribution docs: `SETUP.md`, `CONTRIBUTING.md`
