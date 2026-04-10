# Advanced Turbulence Modeling Documentation

In-depth technical documentation of RANS turbulence models used in this validation study, including implementation details specific to OpenFOAM.

## Table of Contents

1. [RANS Equations & Closure Problem](#rans-equations--closure-problem)
2. [k-ε Turbulence Model](#k-ε-turbulence-model)
3. [k-ω Turbulence Model](#k-ω-turbulence-model)
4. [Residual k-ε Model](#residual-k-ε-model)
5. [Wall Functions vs. Low-Reynolds Treatment](#wall-functions-vs-low-reynolds-treatment)
6. [OpenFOAM Implementation](#openfoam-implementation)
7. [Model Selection Guide](#model-selection-guide)
8. [Limitations & Caveats](#limitations--caveats)

---

## RANS Equations & Closure Problem

### Reynolds Decomposition

Any instantaneous flow variable is decomposed into mean and fluctuating components:

$$\phi(\mathbf{x}, t) = \bar{\phi}(\mathbf{x}) + \phi'(\mathbf{x}, t)$$

where:
- $\bar{\phi}$ = Time-averaged (RANS) component
- $\phi'$ = Fluctuating component, $\overline{\phi'} = 0$

### RANS Equations (Incompressible, Newtonian Fluid)

**Continuity**:
$$\frac{\partial \bar{u}_i}{\partial x_i} = 0$$

**Momentum** (Navier-Stokes with Reynolds stresses):
$$\frac{\partial(\rho \bar{u}_i)}{\partial t} + \frac{\partial(\rho \bar{u}_i \bar{u}_j)}{\partial x_j} = -\frac{\partial \bar{p}}{\partial x_i} + \frac{\partial}{\partial x_j}\left[\mu \frac{\partial \bar{u}_i}{\partial x_j} - \rho \overline{u_i' u_j'}\right]$$

### The Closure Problem

The Reynolds stress tensor $\tau_{ij} = -\rho \overline{u_i' u_j'}$ has **6 independent components** but we have only **1 additional equation** → **System is underdetermined**

**Solution**: Eddy-viscosity hypothesis (Boussinesq, 1877)

$$-\rho \overline{u_i' u_j'} = 2 \mu_t \bar{S}_{ij} - \frac{2}{3} \rho k \delta_{ij}$$

where:
- $\mu_t$ = Turbulent (eddy) viscosity (unknown)
- $\bar{S}_{ij} = \frac{1}{2}\left(\frac{\partial \bar{u}_i}{\partial x_j} + \frac{\partial \bar{u}_j}{\partial x_i}\right)$ = Mean strain rate
- $k = \frac{1}{2} \overline{u_i' u_i'} = $ Turbulent kinetic energy

**Key assumption**: Turbulent stress is aligned with strain rate (linear relationship). **Reality**: Often not true; leads to anisotropy errors.

### Turbulent Kinetic Energy Production

$$P_k = -\rho \overline{u_i' u_j'} \frac{\partial \bar{u}_i}{\partial x_j} = 2 \mu_t \bar{S}_{ij} \bar{S}_{ij}$$

This represents energy transfer from mean flow to turbulent fluctuations.

---

## k-ε Turbulence Model

### Fundamental Concept

Instead of modeling $\mu_t$ directly, use two transport equations for:
- **k**: Turbulent kinetic energy
- **ε**: Dissipation rate (energy lost to heat)

$$\mu_t = \rho C_\mu \frac{k^2}{\varepsilon}$$

This **dimensional analysis**: $[\mu_t] = \frac{kg}{m \cdot s}$, and $\frac{[k]^2}{[\varepsilon]} = \frac{(m/s)^4}{m/s^3} = \frac{m}{s} = \frac{kg}{m \cdot s \cdot \rho}$ ✓

### Transport Equations (Standard, Launder-Sharma)

**Turbulent Kinetic Energy**:
$$\frac{\partial(\rho k)}{\partial t} + \frac{\partial(\rho \bar{u}_j k)}{\partial x_j} = P_k - \rho \varepsilon + \frac{\partial}{\partial x_j}\left[\left(\mu + \frac{\mu_t}{\sigma_k}\right)\frac{\partial k}{\partial x_j}\right]$$

**Dissipation Rate**:
$$\frac{\partial(\rho \varepsilon)}{\partial t} + \frac{\partial(\rho \bar{u}_j \varepsilon)}{\partial x_j} = C_{\varepsilon1} \frac{\varepsilon}{k} P_k - C_{\varepsilon2} \rho \frac{\varepsilon^2}{k} + \frac{\partial}{\partial x_j}\left[\left(\mu + \frac{\mu_t}{\sigma_\varepsilon}\right)\frac{\partial \varepsilon}{\partial x_j}\right]$$

### Physical Interpretation of Terms

| Term | Interpretation | Notes |
|------|---|---|
| $P_k$ | Production of k | Transfer energy from mean flow |
| $\rho \varepsilon$ | Dissipation of k | Conversion to internal energy (heat) |
| $C_{\varepsilon1} \frac{\varepsilon}{k} P_k$ | Production of ε | Linked to k production |
| $C_{\varepsilon2} \rho \frac{\varepsilon^2}{k}$ | Dissipation of ε | Self-regulation; ensures $\varepsilon$ decays correctly |

### Model Constants

| Constant | Value | Origin |
|----------|-------|--------|
| $C_\mu$ | 0.09 | Calibrated from homogeneous shear flow data |
| $C_{\varepsilon1}$ | 1.44 | Empirical; controls production term strength |
| $C_{\varepsilon2}$ | 1.92 | Empirical; controls dissipation term strength |
| $\sigma_k$ | 1.0 | Turbulent Prandtl number for k |
| $\sigma_\varepsilon$ | 1.3 | Turbulent Prandtl number for ε |

### Advantages & Disadvantages

**✅ Advantages**:
1. **Robustness**: Stable even with poor initial conditions
2. **Computational Efficiency**: Fewer iterations needed; larger time steps stable
3. **Well-Tested**: 50+ years of validation data
4. **Wall Functions**: Allows coarser near-wall mesh (y⁺ = 30-300 OK)

**❌ Disadvantages**:
1. **Eddy Viscosity Isotropy**: Assumes stress/strain alignment (false near walls, in swirl)
2. **Over-Production near Stagnation Points**: Can produce too much turbulence
3. **Weak Near-Separation Zones**: Predicts separation too late
4. **Swirl/Rotation Insensitivity**: Uses only scalar k, not directional information

### Behavior in This Study

- Good predictions of **global force coefficients** (Cd, Cl)
- Acceptable **face-averaged Cp** (hit rate 25-50%)
- Weaker **tap-level accuracy** (35-40% hit rate)
- Requires **mesh level 3 (370K cells)** for reasonable accuracy

---

## k-ω Turbulence Model

### Fundamental Concept

Instead of ε (dissipation), use:
- **k**: Turbulent kinetic energy (same as k-ε)
- **ω**: Specific dissipation rate = ε/k

$$\mu_t = \rho \frac{k}{\omega}$$

**Advantage**: ω has better near-wall behavior; goes to zero at wall naturally.

### Transport Equations (Wilcox, 1988)

**Turbulent Kinetic Energy**:
$$\frac{\partial(\rho k)}{\partial t} + \frac{\partial(\rho \bar{u}_j k)}{\partial x_j} = P_k - \beta^* \rho k \omega + \frac{\partial}{\partial x_j}\left[\left(\mu + \sigma_k \mu_t\right)\frac{\partial k}{\partial x_j}\right]$$

**Specific Dissipation Rate**:
$$\frac{\partial(\rho \omega)}{\partial t} + \frac{\partial(\rho \bar{u}_j \omega)}{\partial x_j} = \alpha \frac{\omega}{k} P_k - \beta \rho \omega^2 + \frac{\partial}{\partial x_j}\left[\left(\mu + \sigma_\omega \mu_t\right)\frac{\partial \omega}{\partial x_j}\right]$$

### Model Constants (Wilcox)

| Constant | Value | Notes |
|----------|-------|-------|
| $\alpha$ | 5/9 ≈ 0.556 | Standard value |
| $\beta$ | 3/40 = 0.075 | Standard value |
| $\beta^*$ | 9/100 = 0.09 | Matches $C_\mu$ from k-ε at $\omega = \varepsilon/k$ |
| $\sigma_k$ | 0.5 | Prandtl number for k |
| $\sigma_\omega$ | 0.5 | Prandtl number for ω |

### Relation to k-ε

At equilibrium ($\varepsilon = \beta^* k \omega$):

$$k\text{-}\omega: \quad \mu_t = \rho \frac{k}{\omega} = \rho \frac{k}{\varepsilon/k} = \rho \frac{k^2}{\varepsilon}$$

$$k\text{-}\varepsilon: \quad \mu_t = \rho C_\mu \frac{k^2}{\varepsilon}$$

They're equivalent when $C_\mu = 1$ (not exact, but similar behavior).

### Advantages & Disadvantages

**✅ Advantages**:
1. **Superior Near-Wall Behavior**: ω → ∞ at wall naturally; exact boundary condition
2. **Low-Reynolds Capability**: $y^+ < 1$ resolves viscous sublayer directly
3. **Better Separation Prediction**: Catches separation earlier/more accurately
4. **Swirl Sensitivity**: Responds to rotational effects

**❌ Disadvantages**:
1. **Free-Stream Sensitivity**: ω must be carefully specified far from wall; errors propagate
2. **Computational Cost**: Requires fine near-wall mesh; more iterations for convergence
3. **Numerical Stiffness**: Steep gradients in boundary layer; small time steps/underrelaxation needed
4. **Less Robust**: Can diverge with poor initial conditions or coarse mesh

### Wall Boundary Conditions

**At solid wall** ($y = 0$):

$$k_{wall} = 0$$

$$\omega_{wall} = \frac{6\mu}{\rho \beta y^2} \quad \text{(for } y^+ < 1 \text{)}$$

where $y$ is distance from wall.

**Free-stream values** (far field, at $y \to \infty$):

$$\omega_\infty = \frac{\varepsilon_\infty}{C_\mu k_\infty}$$

**Critical**: Must estimate turbulence far from building to avoid errors.

### Behavior in This Study

- Excellent **near-wall pressure predictions** (tap-level ~ 50-55%)
- Requires **finer mesh** (Mesh 3 or 3.5, ~1-1.3M cells)
- Very **tight solver convergence** needed
- **Wall time**: 2-3x longer than k-ε for equivalent accuracy

---

## Residual k-ε Model

### Enhancement: Reynolds Stress Anisotropy

Standard k-ε assumes:
$$\overline{u_i' u_j'} \propto \bar{S}_{ij}$$

In reality, Reynolds stresses are **anisotropic** (principal axes misaligned with strain):

$$\overline{u_i' u_j'} = 2\mu_t \bar{S}_{ij} - \frac{2}{3}\rho k \delta_{ij} + \rho \text{(anisotropy correction)}$$

### RKE Implementation

The anisotropy correction is modeled using:

$$a_{ij} = \frac{\overline{u_i' u_j'}}{2k} - \frac{1}{3}\delta_{ij}$$

This **Reynolds stress anisotropy tensor** captures non-alignment effects.

**Launder-Sharma RKE variant**: Adds stabilizing corrections for:
- Wall-bounded flows
- Separation zones
- Shear layers

### Governing Equations

Based on k-ε framework with **modified production term**:

$$P_k^{RKE} = P_k^{standard} \times f(\text{anisotropy invariants})$$

The production is adjusted based on local flow geometry, making it more sensitive to:
- Curvature effects
- Separation bubbles
- Secondary flows

### Advantages

**✅**:
1. Better separation prediction than standard k-ε
2. More accurate in high-curvature regions
3. Still computationally efficient (no low-Reynolds requirement)

**❌**:
1. Additional closure coefficients needed
2. More tuning required for different flow types
3. Not universally better (problem-dependent)

### Behavior in This Study

- **Intermediate accuracy**: Between k-ε and k-ω
- **Modest mesh refinement**: Mesh 3.5 (~670K) often sufficient
- **Wall time**: Similar to k-ε
- **Strengths**: Better separation; reasonable tap accuracy (~45%)

---

## Wall Functions vs. Low-Reynolds Treatment

### Wall-Resolved LowReynolds (k-ω standard)

**Grid requirements**: $y^+ \ll 1$ (ideally < 0.1)

**What's resolved**:
1. **Viscous sublayer** ($y^+ < 5$): Direct viscous effects dominate
2. **Buffer layer** ($5 < y^+ < 30$): Transitional; both viscous and turbulent
3. **Log-law region** ($y^+ > 30$): Turbulence production dominates

```
log(u+)
   |    ╱╱╱ log-law ╱╱╱
 20|  ╱╱                ╱╱
   |╱╱ buffer zone    ╱╱
10|╱ viscous sublayer╱
   |___________________
  0 1  10   100    1000
         y+
```

**Cell dimension**:
$$\Delta y = \frac{y^+ \cdot \nu}{u_*}$$

For adverse pressure gradient (separation zone): $u_* \approx 0.01 U_{ref}$, so $\Delta y$ must be very small.

### Wall Functions (k-ε with Standard Wall Function)

**Grid requirements**: $y^+ \approx 30-300$ (much coarser)

**Approach**: Don't resolve boundary layer; use **empirical wall functions**

**Law of the wall** (smooth walls):
$$u^+ = \frac{u}{u_*} = \frac{1}{\kappa} \ln(y^+) + C$$

where:
- $\kappa \approx 0.41$ (von Kármán constant)
- $C \approx 5.2$ (intercept)

**Turbulence at wall**:
$$k_{wall} = \frac{u_*^2}{\sqrt{C_\mu}}$$

$$\varepsilon_{wall} = \frac{u_*^3}{\kappa y}$$

**Benefit**: Much coarser mesh; 50-100x fewer cells in boundary layer.

**Trade-off**: Lose detail of separation bubble; less accurate for separated flows.

### Selection in This Project

| Model | Wall Treatment | Mesh y⁺ |
|-------|---|---|
| k-ε | Wall functions | 30-300 |
| k-ω | Low-Reynolds | <1 |
| RKE | Wall functions | 30-300 |

---

## OpenFOAM Implementation

### Dictionary Files (Case Configuration)

#### turbulenceProperties

Located in `constant/turbulenceProperties`:

```
simulationType RAS;

RAS
{
    RASModel    kEpsilon;           // Models: kEpsilon, kOmega, kOmegaSST, realizableKE, etc.
    turbulence  on;
    printCoeffs on;
    
    kEpsilonCoeffs
    {
        Cmu         0.09;
        C1          1.44;
        C2          1.92;
        sigmaEps    1.3;
        sigmaK      1.0;
    }
}
```

#### fvSchemes (Discretization)

Located in `system/fvSchemes`:

```
divSchemes
{
    // k-ε production: bounded scheme prevents negative production
    div(phi,k)       bounded Gauss upwind;
    div(phi,epsilon) bounded Gauss upwind;
    
    // For k-ω:
    div(phi,k)       bounded Gauss upwind;
    div(phi,omega)   bounded Gauss upwind;
    
    // Non-orthogonal correction
    div((nuEff*dev2(T(grad(U))))) Gauss linear;
}

laplacianSchemes
{
    default         Gauss linear corrected;
}
```

#### fvSolution (Solver Settings)

Located in `system/fvSolution`:

```
solvers
{
    p               // Pressure
    {
        solver          GAMG;
        tolerance       1e-7;
        relTol          0.05;
        smoother        DIC;
    }
    
    U               // Velocity (coupled with p via SIMPLE)
    {
        solver          smoothSolver;
        smoother        symGaussSeidel;
        tolerance       1e-7;
        relTol          0.1;
    }
    
    k               // Turbulent kinetic energy
    {
        solver          smoothSolver;
        smoother        symGaussSeidel;
        tolerance       1e-7;
        relTol          0.1;
    }
    
    epsilon / omega // Dissipation rate (or specific dissipation for ω)
    {
        solver          smoothSolver;
        smoother        symGaussSeidel;
        tolerance       1e-7;
        relTol          0.1;
    }
}

SIMPLE              // Steady-state solver
{
    nNonOrthogonalCorrectors 2;  // Pressure correction iterations
    consistent              yes;  // Enhanced SIMPLE stability
    
    residualControl         // Convergence targets
    {
        p           1e-5;
        U           1e-5;
        k           1e-5;
        epsilon     1e-4;  // or omega for k-ω
    }
}
```

### Boundary Conditions (0/ directory)

#### Inlet (Atmospheric Boundary Layer)

```
k
{
    type        fixedValue;
    value       uniform 0.03;    // Usually k_inlet = (0.03-0.05)*U_ref²
}

epsilon
{
    type        fixedValue;
    value       uniform 1.5e-4;  // = C_mu * k / U_ref (rough estimate)
}
```

#### Wall (Building surface)

```
k
{
    type        kqRWallFunction;  // Wall function for k-ε
    value       uniform 0;
}

epsilon
{
    type        epsilonWallFunction;
    value       uniform 1e-6;
}

// For k-ω (low-Reynolds):
k
{
    type        fixedValue;
    value       uniform 0;
}

omega
{
    type        omegaWallFunction;  // Sets ω based on y+
    value       uniform 1e-6;
}
```

#### Outlet & Sides

```
k
{
    type        zeroGradient;     // Allow flow-out gradient-free
}

epsilon
{
    type        zeroGradient;
}
```

### Key OpenFOAM Utilities

| Utility | Function | Relevant to Project |
|---------|----------|---|
| blockMesh | Structured mesh generation | Case setup |
| snappyHexMesh | Surface refinement | Geometry handling |
| decomposePar | Domain partitioning for MPI | Parallelization |
| simpleFoam | Steady-state RANS solver | Main solver |
| potentialFoam | Initial velocity field (inviscid) | Faster startup |
| postProcess | Extract field data | Post-processing |
| foamPostDict | Access solution at points | Pressure tap extraction |

---

## Model Selection Guide

### Decision Tree

```
START: Choose turbulence model
│
├─ Need coarse mesh? → YES
│  └─ k-ε with wall functions ✓ (cost-effective)
│
├─ Separated flow region? → YES
│  └─ k-ω or RKE (better separation capture)
│
├─ Can afford fine mesh (y⁺ < 1)? → YES
│  └─ k-ω (superior accuracy)
│
├─ Balance computation cost? → YES
│  └─ RKE (good accuracy, reasonable mesh)
│
└─ NO clear preference?
   └─ Run k-ε first, then k-ω if needed
```

### Project-Specific Observations

**For T114/4 building geometry**:

| Model | Mesh levels needed | Typical Hit Rate | Wall Time | Recommendation |
|-------|---|---|---|---|
| k-ε | 3-4 (370K-1M) | 30-50% | Fast | Baseline, quick surveys |
| k-ω | 3-3.5 (1-1.3M) | 45-55% | Slow | For publication; best accuracy |
| RKE | 3-3.5 (670K-1M) | 40-50% | Medium | Balance option |

**For publication/design use**: k-ω with fine mesh recommended despite cost.

**For preliminary studies**: k-ε is practical baseline.

---

## Limitations & Caveats

### Inherent Model Limitations

1. **Isotropic Eddy Viscosity**
   - Assumes stress aligned with strain
   - False in: rotating flows, swirl, strong curvature
   - Errors ~10-20% in separation zones

2. **No Compressibility Effect** (k-ε, k-ω standard)
   - Valid for M < 0.3 (Mach number)
   - Wind engineering: always valid

3. **No Anisotropy Capture** (k-ε, k-ω standard)
   - RKE helps but not perfect
   - Full solution: Reynolds Stress Models (7+ equations, expensive)

### Application Limits (This Study)

- **Neutral boundary layer only**: No stratification (stable/unstable)
- **Steady-state**: No time-varying winds or vortex shedding
- **Single building**: No building-to-building interaction
- **Smooth surfaces**: Empirical for rough walls

### How to Use Results Appropriately

✅ **Valid for**:
- Steady wind loading estimation
- Comparing model performance
- Exploring mesh sensitivity
- Training/educational purposes

❌ **Not appropriate for**:
- Multiple wind speeds (rerun case for each)
- Time-dependent loading (need LES or URANS)
- Cladding design in complex shapes (local flow details)
- Extreme winds (nonlinear effects, might need LES)

---

## Further Reading

For deeper dives:

1. **Spalart, P. R. (2009)** - "Trends in turbulence treatments" - Annual Review of Fluid Mechanics
2. **Menter, F. R. (1993)** - SST k-ω refinements
3. **Craft, R. A., et al.** - Reynolds stress closure details
4. **OpenFOAM User Guide** (online) - Implementation specifics

---

<div align="center">

**Turbulence Modeling Documentation**  
*Prepared for CWE Validation Study*  
*April 2026*

</div>

