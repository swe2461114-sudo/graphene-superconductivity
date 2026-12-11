# Monolayer LiC6
Structure: a = 4.26 A, c = 20.0 A (vacuum height is a handout proposal, convergence not tested),
Li 1.83 A above the carbon plane. Not relaxed with our pseudopotentials.

## [QE] results (runs/superconductivity/mono-lic6)
- SCF: 12 iterations, 24 k-points, 12 symmetry operations, 27 electrons.
- E_F(SCF) = -1.0609 eV, E_F(NSCF 36x36x1) = -1.0615 eV.
- N(E_F) = 1.985 states/eV per cell (ratio to bulk 1.78; smearing not converged).
- Gamma, E-E_F (eV): -1.706 (x2), -1.340 (x2), -0.582, +2.415, +2.961.
- M, E-E_F (eV): 0.118, 1.710, 1.990.

## [LIT] / [NUM]
lambda = 0.61, omega_log = 277.8 cm-1, Tc(paper) = 8.1 K; Python Tc = 8.165 K.
Related: [[bulk-lic6]], [[interlayer-state]], [[phonon]], [[critical-temperature]]
