# Research Methodology & Validation Approach

Comprehensive documentation of the CFD validation study design, turbulence models, mesh strategy, and validation metrics.

## Table of Contents

1. [Study Overview](#study-overview)
2. [Turbulence Models](#turbulence-models)
3. [Computational Domain & Mesh](#computational-domain--mesh)
4. [Mesh Sensitivity Strategy](#mesh-sensitivity-strategy)
5. [Validation Metrics](#validation-metrics)
6. [Hardware & Performance](#hardware--performance)
7. [Convergence Criteria](#convergence-criteria)
8. [Uncertainty & Error Analysis](#uncertainty--error-analysis)

---

## Study Overview

### Research Question

*How accurately do different RANS turbulence models (k-ε, k-ω, RKE) in OpenFOAM predict wind-induced pressure coefficients on a high-rise building model, and what mesh refinement level is optimal for each model?*

### Objectives

1. **Validate OpenFOAM turbulence models** against experimental TPU data
2. **Determine optimal mesh** for each turbulence model via sensitivity study
3. **Quantify computational cost** vs. accuracy trade-offs
4. **Provide best-practice guidance** for CFD practitioners

### Scope

- **Geometry**: T114/4 high-rise building model (realistic, 400 experimental pressure taps)
- **Wind Condition**: Neutral boundary layer, single speed (validation case)
- **Simulation Type**: Steady-state Reynolds-Averaged Navier-Stokes (RANS)
- **Comparison**: 4 faces (Windward, Leeward, R-Sideward, L-Sideward)

---

## Turbulence Models

### 1. k-ε (Standard Launder-Sharma)

**Governing Equations** (RANS with Boussinesq eddy viscosity):

$$\frac{\partial(\rho \tilde{u}_i)}{\partial t} + \frac{\partial(\rho \tilde{u}_i \tilde{u}_j)}{\partial x_j} = -\frac{\partial p}{\partial x_i} + \frac{\partial}{\partial x_j}\left[\left(\mu + \mu_t\right)\frac{\partial \tilde{u}_i}{\partial x_j}\right]$$

Where eddy viscosity:
$$\mu_t = \rho C_\mu \frac{k^2}{\varepsilon}$$

**Transport Equations**:

$$\frac{\partial(\rho k)}{\partial t} + \frac{\partial(\rho \tilde{u}_j k)}{\partial x_j} = \frac{\partial}{\partial x_j}\left[\left(\mu + \frac{\mu_t}{\sigma_k}\right)\frac{\partial k}{\partial x_j}\right] + P_k - \rho \varepsilon$$

$$\frac{\partial(\rho \varepsilon)}{\partial t} + \frac{\partial(\rho \tilde{u}_j \varepsilon)}{\partial x_j} = \frac{\partial}{\partial x_j}\left[\left(\mu + \frac{\mu_t}{\sigma_\varepsilon}\right)\frac{\partial \varepsilon}{\partial x_j}\right] + C_{\varepsilon1} \frac{\varepsilon}{k} P_k - C_{\varepsilon2} \rho \frac{\varepsilon^2}{k}$$

**Model Constants** (Launder & Sharma, 1974):
- $C_\mu = 0.09$
- $C_{\varepsilon1} = 1.44$
- $C_{\varepsilon2} = 1.92$
- $\sigma_k = 1.0$, $\sigma_\varepsilon = 1.3$

**Characteristics**:
- ✅ **Pros**: Robust, well-tested, computationally efficient
- ❌ **Cons**: Known to over-predict turbulent stresses; poor near-wall accuracy without wall functions

**Wall Treatment**:
- Wall functions employed (analytic layer)
- $y^+ = 30-300$ acceptable range (coarser near-wall resolution than k-ω)

---

### 2. k-ω (Menter's Standard k-ω)

**Transport Equations**:

$$\frac{\partial(\rho k)}{\partial t} + \frac{\partial(\rho \tilde{u}_j k)}{\partial x_j} = \frac{\partial}{\partial x_j}\left[\left(\mu + \sigma_k \mu_t\right)\frac{\partial k}{\partial x_j}\right] + P_k - \beta^* \rho k \omega$$

$$\frac{\partial(\rho \omega)}{\partial t} + \frac{\partial(\rho \tilde{u}_j \omega)}{\partial x_j} = \frac{\partial}{\partial x_j}\left[\left(\mu + \sigma_\omega \mu_t\right)\frac{\partial \omega}{\partial x_j}\right] + \alpha \frac{\omega}{k} P_k - \beta \rho \omega^2$$

**Eddy Viscosity**:
$$\mu_t = \rho \frac{k}{\omega}$$

**Model Constants** (Wilcox, 1988):
- $\alpha = 5/9$
- $\beta = 3/40$
- $\beta^* = 9/100$
- $\sigma_k = 0.5$, $\sigma_\omega = 0.5$

**Characteristics**:
- ✅ **Pros**: Excellent near-wall behavior; requires mesh-dependent boundary layer resolution
- ❌ **Cons**: Sensitive to free-stream values; coarser far-field can cause instability

**Wall Treatment**:
- **Low-Reynolds mode**: $y^+ < 1$ required
- Most refined meshes in this study utilize this requirement

---

### 3. Residual k-ε (RKE)

**Variant**: Launder-Sharma k-ε with residual stress tensor closure (anisotropy effects)

**Enhanced Transport**:
- Accounts for Reynolds stress anisotropy near walls
- Slower dissipation near boundaries
- Better prediction of separation zones

**Characteristics**:
- ✅ **Pros**: Improved shear flow and separation prediction
- ❌ **Cons**: More computationally expensive; added model coefficients

---

## Computational Domain & Mesh

### Domain Geometry

```
        ╭─────────────────────────╮
        │                         │  8H
        │                         │
        │       ╭─────╮           │
        │       │     │ H         │  Building (T114/4)
        │       │     │           │
        │       ╰─────╯           │
        │                         │
        ╰─────────────────────────╯
           5H        5H
```

**Dimensions**:
- Upstream: 5H (fully developed profile)
- Lateral: ±2.5H each side
- Vertical: 8H
- Downstream: 5H (flow recovery region)

**Total Domain**: 10H × 5H × 8H

### Mesh Strategy

#### Structured Mesh with Boundary Layer Refinement

**Generation Tool**: Salomé (using native meshing) or Gmsh + blockMesh

**Boundary Layer Resolution**:
- **10 layers** in vertical direction near building surface
- **Aspect ratio** = 1.1 (gradual growth)
- **Total B.L. thickness**: ~0.5H above building

**Mesh Types**:

| Mesh Level | Approx. Cells | y⁺ (k-ε) | y⁺ (k-ω) | Use Case |
|-----------|---------------|----------|----------|----------|
| 1 | 40K - 106K | 50-100 | 500+ | Feasibility, coarse |
| 2 | 70K - 210K | 30-50 | 100-200 | Early convergence check |
| 3 | 370K - 1.3M | 5-10 | 2-5 | Target accuracy |
| 3.5 | 670K - (varies) | 2-5 | 1-2 | Optimal region |
| 4 | 1M - varies | 1-2 | <1 | Fine mesh |
| 5 | 2M+ | <0.5 | <0.5 | Over-refined (diminishing return) |

**Note on y⁺ Values**:
- $y^+ = \frac{u_* y}{\nu}$ where $u_* = \sqrt{\tau_w/\rho}$
- Friction velocity $u_*$ computed from CFD results iteratively
- Values vary across domain (highest near flow separation)

#### Mesh Generation (blockMesh / snappyHexMesh)

**Block Structure** (blockMesh):
- Hexahedral base mesh
- Refined regions around building
- Coarser far-field to reduce total cells

**Surface Refinement** (snappyHexMesh):
- Snap mesh to building surface
- Refine boundary layer
- Remove small features

---

## Mesh Sensitivity Strategy

### Hierarchy

**k-ε & RKE**: (5 mesh levels)
```
40K → 70K → 370K → 670K → 1M
├─ Coarse
├─ C. Medium
├─ Fine
├─ Target 
└─ Very Fine
```

**k-ω**: (5 mesh levels with finer near-wall)
```
106K → 210K → 1.3M → 1.8M → 2.5M
├─ Coarse (higher y⁺)
├─ C. Medium
├─ Fine
├─ Target
└─ Very Fine
```

### Methodology

1. **Run series** of simulations with increasing mesh refinement
2. **Extract metrics** from each: Pressure coefficient (Cp), Drag (Cd), Lift (Cl), y⁺
3. **Plot convergence** curves
4. **Identify plateau**: Where further refinement doesn't improve results
5. **Select optimal**: Best accuracy-vs-cost balance

### Convergence Tolerance

**Solution convergence** (within each mesh level):
- Pressure: residuals < 1×10⁻⁵
- Velocity: residuals < 1×10⁻⁵
- Turbulence: residuals < 1×10⁻⁴

**Force stability**: Oscillations < 0.5% over final 500 iterations

---

## Validation Metrics

### 1. Face-Averaged Pressure Coefficient Error

$$\overline{C_p} = \frac{1}{n_{taps}} \sum_{i=1}^{n_{taps}} C_{p,i}$$

$$\text{Error} = |\overline{C_p}^{CFD} - \overline{C_p}^{WT}|$$

where WT = Wind Tunnel (TPU experimental data)

**Interpretation**:
- Mean pressure difference per face
- Sensitive to global pressure distribution
- 4 values total (one per face)

### 2. Hit Rate – Face-Level

$$\text{Hit Rate}_{face} = \frac{|\text{Faces within tolerance}|}{4} \times 100\%$$

**Tolerance**: ΔCp < 0.25 (Franke et al., 2007)

**Reasoning**: 0.25 Cp units = ~10% error in typical building loads

**Interpretation**:
- 100% = All 4 faces predict accurate mean pressure
- 75% = 3 faces correct, 1 off
- 50% = 2 faces correct, 2 off
- See results: Often k-ε achieves 25-50% at optimal mesh

### 3. Hit Rate – Tap-Level

$$\text{Hit Rate}_{tap} = \frac{n_{taps \text{ within tolerance}}}{400} \times 100\%$$

**Tolerance**: |Cp(CFD) - Cp(WT)| < 0.25

**Interpretation**:
- Fraction of 400 individual pressure taps matching experiments
- More stringent than face-average
- Typical ranges: 30-60% on good meshes

**Formula Explanation**:

Both hit rates count taps where:
$$|C_{p,cfd,i} - C_{p,wt,i}| \leq 0.25$$

This 0.25 threshold comes from Franke et al. 2007 COST guidelines for acceptable CFD accuracy.

### 4. Root Mean Square Error (RMSE)

$$\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(C_{p,cfd,i} - C_{p,wt,i})^2}$$

**Use**: Sensitive to outliers; accounts for magnitude of errors

### 5. Wall Distance Parameter y⁺

$$y^+ = \frac{u_\tau \cdot y}{\nu}$$

- $u_\tau$ = friction velocity at wall
- $y$ = distance from wall
- $\nu$ = kinematic viscosity

**Optimal ranges**:
- k-ε: 30-300 (wall functions)
- k-ω: <1 (resolves viscous sublayer)

**Validation**: Check maximum y⁺ on building surface

---

## Hardware & Performance

### Reference Hardware

**CPU**: Intel Core i7-14700K
- **Architecture**: P+E core hybrid (8 P-cores + 12 E-cores = 20 total, but only P-cores used)
- **Clock**: 5.6 GHz (all-P-core boost)
- **L3 Cache**: 33 MB (shared)
- **L2 Cache**: 28 MB total (3.5 MB per P-core)
- **Memory Bandwidth**: 89.6 GB/s (DDR5)

**Memory**: 32 GB DDR5-5600
- **Channels**: 2 (secondary bottleneck)
- **Bandwidth**: Limited by channel count, not DRAM speed

**Parallelization**: 8 processes (P-cores only)

### Performance Characteristics

#### Wall-Time Estimates (8 P-cores, single simulation)

| Mesh | Cells | Time (hours) | Per 1K Cells |
|------|-------|--------------|-------------|
| 1 | 40K | 2.5 | 6.25 s/cell |
| 2 | 70K | 4.2 | 6 s/cell |
| 3 | 370K | 8.5 | 2.3 s/cell |
| 3.5 | 670K | 11.0 | 1.64 s/cell |
| 4 | 1M | 14.0 | 1.4 s/cell |

**Observation**: Solver speedup diminishes with mesh size due to memory bandwidth limitation.

#### Computational Bottlenecks

1. **Matrix Solutions** (60% of runtime)
   - Pressure-velocity coupling requires iterative solvers
   - Matrix size ∝ cell count
   - Convergence time increases with ill-conditioning

2. **Memory Bandwidth** (Critical)
   - DDR5-5600 with 2 channels ≈ 90 GB/s
   - Each iteration requires:
     - Read velocity components (3×FP64)
     - Read pressure field (1×FP64)
     - Read and update turbulence (2-3×FP64)
     - Write results
   - **Theoretical min**: 8×n_cells×8 bytes → for 1M cells ≈ 64 GB per iteration
   - With ~1000 iterations → bandwidth bottleneck evident
   - Available bandwidth shared with OS (~10% utilization loss)

3. **CPU Utilization**
   - Typical: 85-95% across 8 P-cores
   - Imbalance phases: IO, MPI communication
   - E-cores unused (intentionally for efficiency)

#### MPI Scaling

**Scaling Efficiency**: ~85% (ideal = 100%)

```
1 core: 1.0x baseline
2 cores: 1.85x (92.5%)
4 cores: 3.6x (90%)
8 cores: 6.8x (85%)
```

**Rationale**:
- MPI communication overhead ~10-15%
- Load imbalance (unequal cell distribution)
- Boundary layer synchronization cost

---

## Convergence Criteria

### Solution Convergence (Within a Case)

**Residuals**:
$$\text{Residual}_i^n = \frac{\sum_p |a_p \phi_p^{n} - b^n|}{\sum_p |a_p \phi_p^{n}|}$$

**Target**: 
- Pressure: < 1×10⁻⁵
- Velocity (U, V, W): < 1×10⁻⁵ each
- Turbulent kinetic energy (k): < 1×10⁻⁴
- Dissipation rate (ε) or specific dissipation (ω): < 1×10⁻⁴

**Force Coefficient Stability**:
- Monitor Cd, Cp,min, Cl over iterations
- Acceptable oscillation: < 0.5% over final 500 iterations
- Asymptote indicates convergence

### Mesh Convergence (Sensitivity Study)

**Richardson Extrapolation** (Grid Convergence Index, GCI):

$$\text{GCI} = \frac{F_s |x_2 - x_1|}{|r|^p - 1}$$

where:
- $x_2$ = Results on coarser mesh
- $x_1$ = Results on finer mesh
- $r$ = grid refinement ratio
- $p$ = order of discretization (2 for our schemes)
- $F_s$ = safety factor (1.25 typical)

**Application**:
- Compute GCI between consecutive mesh levels
- GCI < 5% indicates sufficiently refined mesh
- Diminishing returns if GCI barely decreases

---

## Uncertainty & Error Analysis

### Types of Error

#### Discretization Error (Dominant)

**Source**: Finite-volume discretization of PDEs

**Estimate**: Via mesh convergence study (GCI method above)

**Mitigation**:
- Second-order spatial discretization (bounded schemes)
- Iterative solver convergence to tight tolerance

#### Turbulence Closure Error

**Source**: RANS eddy-viscosity assumption

**Reality**: Actual Reynolds stresses non-aligned with strain rate

**Mitigation**:
- Compare multiple models (k-ε, k-ω, RKE)
- Quantify spread in results

#### Domain Size Error

**Source**: Artificial boundaries at finite domain extents

**Impact**: ±3-5% on force coefficients for domain size 5H×5H×8H

**Mitigation**: Conduct minimal sensitivity check (optional)

### Combined Uncertainty

**Overall Accuracy Envelope**:

$$\Delta C_p^{total} = \sqrt{(\Delta C_p^{disc})^2 + (\Delta C_p^{turb})^2 + (\Delta C_p^{expt})^2}$$

**Experimental uncertainty** (TPU): ~0.03 Cp (small compared to discretization)

**Typical project result**: ΔCp ≈ 0.15-0.25 on optimal mesh = 6-10% relative error

---

## Best Practices Summary

| Aspect | Recommendation | Rationale |
|--------|---|---|
| **Mesh Size** | Start coarse, refine systematically | Computational cost exponential |
| **Turbulence Model** | Use k-ω if y⁺ < 1 possible; k-ε with wall functions | Model validity ranges |
| **Solver Settings** | 2nd-order schemes, tight tolerances | Discretization error dominance |
| **Validation** | Multiple metrics (hit rate, RMSE, y⁺) | Single metric can be misleading |
| **Documentation** | Record all parameters, cite sources | Reproducibility and peer review |

---

<div align="center">

**Methodology Document**  
*April 2026*  
*For questions, see METHODOLOGY.md or consult research literature.*

</div>

