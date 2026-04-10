k-omega SST Case Setup
======================
Copy these files into your tpy_case_k_w directory:

FILES TO COPY:
  0/U          -> tpy_case_k_w/0/U
  0/p          -> tpy_case_k_w/0/p
  0/k          -> tpy_case_k_w/0/k
  0/omega      -> tpy_case_k_w/0/omega       (NEW - replaces epsilon)
  0/nut        -> tpy_case_k_w/0/nut
  0/include/frontBackUpperPatches -> copy from original tpu_case

  constant/momentumTransport  -> tpy_case_k_w/constant/momentumTransport
  constant/transportProperties -> tpy_case_k_w/constant/transportProperties

FILES TO COPY FROM tpu_case UNCHANGED:
  system/blockMeshDict         (use med-coarse: 52 25 14)
  system/snappyHexMeshDict
  system/controlDict
  system/fvSchemes
  system/fvSolution
  constant/triSurface/Tower-Body.stl

DO NOT copy:
  0/epsilon    (not needed for k-omega SST)

KEY DIFFERENCE from k-epsilon:
  - omega replaces epsilon
  - omega_init = 17.06 / (0.09 * 2.037) = 93.1 s^-1
  - omegaWallFunction on ground and building (replaces epsilonWallFunction)
  - atmBoundaryLayerInletOmega on inlet (replaces atmBoundaryLayerInletEpsilon)

RUN SEQUENCE:
  python3 rotate_stl.py constant/triSurface/Tower-Body.stl 0.001 30 constant/triSurface/Tower-Body_rot30.stl
  blockMesh
  surfaceFeatures
  snappyHexMesh -overwrite
  simpleFoam
  postProcess -latestTime

SAVE RESULTS:
  mkdir -p postProcessing/tapProbes_kOmegaSST/5000
  cp postProcessing/tapProbes/5000/p postProcessing/tapProbes_kOmegaSST/5000/p
  mkdir -p postProcessing/inletProbes_kOmegaSST/5000
  cp postProcessing/inletProbes/5000/p postProcessing/inletProbes_kOmegaSST/5000/p











what to add

On what would make this publishable — here is an honest assessment:
The core scientific contribution is genuinely interesting: the counter-intuitive mesh sensitivity result and the controlled turbulence model comparison provide a clean, reproducible demonstration of RANS limitations at oblique incidence. To reach journal level you would need:

A proper wall resolution study. Report y+y^+
y+ values for each mesh level. Journals will always ask whether wall function applicability was verified (y+>30y^+ > 30
y+>30).

Velocity field validation. CpC_p
Cp​ alone is not enough. Adding even one or two streamwise velocity profiles compared to TPU data would strengthen the methodology section considerably.

Quantified uncertainty. The hit rate is a binary metric. Adding RMSE and the R2R^2
R2 values per face per model turns the validation into something statistically rigorous.

A second wind direction. One case study is a demonstration; two wind directions with consistent findings becomes a generalizable conclusion.
The \textemdash placeholders in the tables should become N/A or the column should be omitted for the WT row for cleaner typesetting in a journal submission.
