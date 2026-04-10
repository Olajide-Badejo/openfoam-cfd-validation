# Bibliography & References

Complete list of publications, standards, and references used in this CFD validation study.

## Table of Contents

1. [Primary References](#primary-references)
2. [Turbulence Modeling](#turbulence-modeling)
3. [CFD Methodology](#cfd-methodology)
4. [Experimental Data & Validation](#experimental-data--validation)
5. [Wind Engineering Standards](#wind-engineering-standards)
6. [Computational Methods](#computational-methods)
7. [OpenFOAM Documentation](#openfoam-documentation)

---

## Primary References

### Simulation Subject Matter

**Tamura et al. (2008)** - TPU Aerodynamic Database
- Tamura, T., Yoshie, R., Okuda, Y., Tsuchiya, M., & Murakami, S.
- *Experimental database on the surface wind pressure of buildings and design wind loads for Taiwan region*
- Journal of Wind Engineering and Industrial Aerodynamics, 96(12), 2059-2077.
- DOI: 10.1016/j.jweia.2008.09.007
- **Usage**: Experimental validation reference; 400 pressure tap measurements on T114/4 building

**Franke et al. (2007)** - COST Guidelines
- Franke, J., Hirsch, C., Jensen, A. G., Kreitmeier, H. W., & Schatzmann, M.
- *Best practice guideline for the CFD simulation of flows in the urban environment*
- COST Action C26: Urban Flows, Meteorologische Zeitschrift, 16(5), 551-562.
- DOI: 10.1127/0941-2948/2007/0210
- **Usage**: Mesh convergence criteria; hit rate threshold (Δ Cp ≤ 0.25); CFD uncertainty guidelines

---

## Turbulence Modeling

### k-ε Models

**Launder & Sharma (1974)** - Standard k-ε Turbulence Model
- Launder, B. E., & Sharma, B. I.
- *Application of the energy-dissipation model of turbulence to the calculation of flow near a spinning disc*
- Letters in Heat and Mass Transfer, 1(2), 131-137.
- **Usage**: Foundational k-ε model equations; empirical constants

**Launder & Spalding (1972)** - Original k-ε Derivation
- Launder, B. E., & Spalding, D. B.
- *Mathematical models of turbulence*
- Academic Press.
- **Usage**: Theoretical foundation for two-equation turbulence models

### k-ω Models

**Wilcox (1988)** - Standard k-ω Model
- Wilcox, D. C.
- *Reassessment of the scale-determining equation for advanced turbulence models*
- AIAA Journal, 26(11), 1299-1310.
- DOI: 10.2514/3.10041
- **Usage**: Model constants; wall treatment recommendations; near-wall superiority

**Menter (1992)** - SST k-ω (Shear Stress Transport)
- Menter, F. R.
- *Improved two-equation turbulence models for aerodynamic flows*
- AIAA Paper 92-0439.
- **Usage**: Blending function concept; improved k-ω robustness (referenced for context)

### Residual Stress Closures

**Craft et al. (1996)** - Anisotropy-Resolving Models
- Craft, R. A., Launder, B. E., & Suga, K.
- *Development and application of a cubic eddy-viscosity model of turbulence*
- International Journal of Heat and Fluid Flow, 17(2), 108-115.
- DOI: 10.1016/0142-727X(95)00079-6
- **Usage**: Conceptual basis for residual k-ε model improvements

---

## CFD Methodology

### Finite Volume Methods

**Patankar (1980)** - Foundational FVM Text
- Patankar, S. V.
- *Numerical Heat Transfer and Fluid Flow*
- Hemisphere Publishing Corporation.
- **Usage**: Finite volume discretization theory; pressure-velocity coupling

**Versteeg & Malalasekera (2007)** - CFD Fundamentals
- Versteeg, H. K., & Malalasekera, W.
- *An Introduction to Computational Fluid Dynamics: The Finite Volume Method (2nd ed.)*
- Pearson Education.
- ISBN: 978-0131274983
- **Usage**: Best practices in CFD; SIMPLE algorithm; discretization schemes

### Discretization & Convergence

**Leonard (1979)** - TVD Schemes
- Leonard, B. P.
- *A stable and accurate convective modelling procedure based on quadratic upstream interpolation*
- Computer Methods in Applied Mechanics and Engineering, 19(1), 59-98.
- DOI: 10.1016/0045-7825(79)90034-3
- **Usage**: Second-order bounded schemes; flux limiters (context)

**Jasak et al. (2007)** - OpenFOAM Numerical Schemes
- Jasak, H., Jemcov, A., & Uroić, B.
- *OpenFOAM: A C++ Library for Complex Physics Simulations*
- Proceedings of International Workshop on Coupled Methods in Numerical Dynamics, IUC, Dubrovnik, Croatia.
- **Usage**: Implementation of numerical schemes in OpenFOAM

---

## Experimental Data & Validation

### TPU Database Details

**Tamura et al. (2004)** - Initial Database Description
- Tamura, T., Okuda, Y., & Tsuchiya, M.
- *Experimental database of unsteady surface pressure applied on buildings*
- Tokyo Polytechnic University, internal report.
- **Usage**: Tap locations; measurement apparatus; data quality

### Grid Convergence Index

**Roache (1994)** - GCI Method
- Roache, P. J.
- *Perspective: a method for uniform reporting of grid refinement studies*
- Journal of Fluids Engineering, 116(3), 405-413.
- DOI: 10.1115/1.2910291
- **Usage**: Quantifying discretization error; mesh convergence assessment

---

## Wind Engineering Standards

### Design Standards Referencing CFD

**EN 1991-1-4 (2005)** - Eurocode 1: Wind Actions
- European Committee for Standardization
- *Actions on structures – Part 1-4: General actions – Wind actions*
- **Usage**: Standard building geometry; reference pressures; acceptability thresholds

**ASCE/SEI 49-21 (2021)** - Wind Tunnel Testing
- American Society of Civil Engineers
- *Wind Tunnel Testing for Buildings and Other Structures*
- **Usage**: Wind tunnel pressure measurement standards (reference for comparison)

### Urban Microclimate

**Britter & Hanna (2003)** - Urban Flow Modeling
- Britter, R. E., & Hanna, S. R.
- *Flow and dispersion in urban areas*
- Annual Review of Fluid Mechanics, 35, 469-496.
- DOI: 10.1146/annurev.fluid.35.101101.161147
- **Usage**: Boundary conditions; zero-plane displacement

---

## Computational Methods

### Iterative Solvers

**Saad (2003)** - GMRES & Krylov Methods
- Saad, Y.
- *Iterative Methods for Sparse Linear Systems (2nd ed.)*
- SIAM.
- ISBN: 978-0898715346
- **Usage**: Convergence theory for iterative solvers; residual definitions

**Hackbusch (1994)** - Multigrid Methods
- Hackbusch, W.
- *Iterative Solution of Large Sparse Systems of Equations*
- Springer-Verlag.
- **Usage**: Multigrid acceleration in OpenFOAM solvers

### Parallel Computing

**Gropp et al. (1999)** - MPI Standard
- Gropp, W., Lusk, E., & Skjellum, A.
- *Using MPI: Portable Parallel Programming with the Message-Passing Interface (2nd ed.)*
- MIT Press.
- ISBN: 978-0262571128
- **Usage**: MPI communication model; parallel decomposition strategies

**OpenMPI** - Implementation
- Gabriel, E., et al.
- *Open MPI: Goals, Concept, and Design of a Next Generation MPI Implementation*
- PVM/MPI Workshop, Budapest, Hungary.
- **Usage**: MPI runtime used for parallelization

---

## OpenFOAM Documentation

### Official Sources

**OpenFOAM Foundation** (https://www.openfoam.com/)
- OpenFOAM v2024 User Guide
- **Usage**: Solver options; boundary conditions; turbulence model implementations in OpenFOAM

**Jasak et al. - OpenFOAM Comprehensive**
- Various technical notes on simpleFoam, snappyHexMesh, decomposePar
- Available at: https://github.com/OpenFOAM/OpenFOAM-dev
- **Usage**: Utility documentation; multiphase capabilities; solver configurations

### Third-Party Resources

**Holzmann, T. (2019)** - OpenFOAM Tutorials & Theory
- Holzmann, T.
- *Mathematics, Numerics, Derivations and OpenFOAM®: A Complete & Self-Contained Formulation for Computational Fluid Mechanics*
- Self-published; freely available online.
- **Usage**: Detailed OpenFOAM solver theory; boundary condition specification

---

## Supplementary References

### Building Aerodynamics

**Holmes, J. D. (2015)** - Wind Loading
- Holmes, J. D.
- *Wind Loading of Structures (3rd ed.)*
- Routledge.
- ISBN: 978-0415872683
- **Usage**: Context for pressure coefficients; design wind speeds

### Numerical Weather Prediction (Context)

**Skamarock et al. (2019)** - WRF Model Description
- Skamarock, W. C., et al.
- *A Description of the Advanced Research WRF Model Version 4*
- NCAR Technical Note NCAR/TN-556+STR.
- DOI: 10.5065/1dfh-6p97
- **Usage**: Reference for atmospheric boundary layer profiles (context)

---

## Standards & Guidelines Summary

| Reference | Year | Key Use in Project |
|-----------|------|-------------------|
| Franke et al. (COST) | 2007 | Convergence criteria, ΔCp ≤ 0.25 |
| Tamura et al. (TPU) | 2008 | Experimental validation data |
| Versteeg & Malalasekera | 2007 | FVM theory & best practices |
| Roache (GCI) | 1994 | Mesh convergence quantification |
| OpenFOAM Documentation | 2024 | Solver implementation details |
| EN 1991-1-4 | 2005 | Design context, wind loads |

---

## Citing This Project

### BibTeX Format

```bibtex
@mastersthesis{badejo2026cwd,
  author = {Badejo, Olajide Ayomide},
  title = {CFD Simulation of Wind-Induced Surface Pressure Coefficients 
           on High-Rise Buildings: Validation Against the {TPU} Aerodynamic Database},
  year = {2026},
  school = {Ruhr-Universität Bochum},
  address = {Bochum, Germany},
  note = {Course: Computational Wind Engineering, Semester: Winter 2025/26}
}

@misc{badejo2026github,
  author = {Badejo, Olajide Ayomide},
  title = {{CWD} Validation Study Repository},
  year = {2026},
  publisher = {GitHub},
  howpublished = {\url{https://github.com/yourusername/cwd-validation}},
  note = {With reproducible OpenFOAM cases and post-processing scripts}
}
```

### MLA Format

Badejo, Olajide Ayomide. "CFD Simulation of Wind-Induced Surface Pressure Coefficients on High-Rise Buildings: Validation Against the TPU Aerodynamic Database." Master's thesis, Ruhr-Universität Bochum, 2026.

### Citation Note

Please cite both the original TPU work (Tamura et al., 2008) and the COST guidelines (Franke et al., 2007) when referencing validation methodology from this project.

---

## Notes on Reference Quality

- ✅ **Peer-reviewed journals**: Primary for theory and validation standards
- ✅ **Technical reports**: Official documentation (NCAR, COST)
- ✅ **Textbooks**: Foundational methods and best practices
- ⚠️ **GitHub repositories**: Useful for implementation, but cross-check with papers
- ⚠️ **Blog posts/tutorials**: Educational value but verify against formal sources

---

## Related Work (Not Directly Cited, But Relevant)

For extended reading on related topics:

- **Wind Tunnel Studies**: ASCE 49-21 standards and related database studies
- **RANS vs. LES**: Spalart (2009, *Annual Review of Fluid Mechanics*) on RANS limitations
- **Urban CFD**: COST Action ES0902 urban climate modeling
- **High Performance Computing in CFD**: Chien et al. (2016) *Computer & Fluids*

---

<div align="center">

**References Document**  
*Last Updated: April 2026*  
*For corrections or additions, open an issue or PR.*

</div>

