# Bulk LiC6
Structure: a = 4.29 A, c = 3.66 A (paper Table 1 via handout), Li at hollow site, 7 atoms
in the sqrt3 x sqrt3 cell. Pseudopotentials: C.pz-hgh.UPF, Li.pz-s-hgh.UPF (semicore,
differs from handout).

## [QE] results (runs/superconductivity/bulk-lic6)
- SCF: converged in 8 iterations. E_F(SCF) = 8.5119 eV, E_F(NSCF) = 8.5153 eV.
- N(E_F) = 1.113 states/eV per cell (degauss 0.02 Ry, convergence NOT checked).
- Gamma, E-E_F (eV): -1.377 (x2), -0.995 (x2), +1.288.
- M, E-E_F (eV): 0.439, 2.444.
- The +1.288 eV Gamma state is unoccupied; orbital character NOT checked (no projwfc for bulk).

## [LIT] / [NUM]
lambda = 0.33, omega_log = 715.7 cm-1, Tc(paper) = 0.9 K; Python Tc = 0.625 K (diff 0.275 K, cause not investigated).
Related: [[monolayer-lic6]], [[interlayer-state]], [[quantum-confinement]], [[allen-dynes-formula]]
