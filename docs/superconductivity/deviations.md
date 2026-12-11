# Deviations from the lab handout

- Lithium pseudopotential: Li.pz-s-hgh.UPF (semicore, z_valence = 3)
  was used instead of the handout's Li.pz-hgh.UPF.
  Total valence electrons per LiC6 cell: 6*4 + 3 = 27.
- Both pseudopotentials are LDA (SLA-PZ-NOGX-NOGC); SHA-256 values are in
  pseudopotential-sha256.txt.

# Unverified educational settings (not given by the handout; convergence required)

- nbnd = 24, smearing = mv, degauss = 0.02 Ry, conv_thr = 1.0d-10
- NSCF grids: monolayer 36x36x1, bulk 18x18x18; bulk SCF 12x12x12
- Band path: 40 k-points per segment (Gamma-M-K-Gamma)
- ecutrho = 4*ecutwfc = 260 Ry (QE norm-conserving default)
- Monolayer cell height c = 20 A is a handout proposal; vacuum convergence pending.

# Observations (from actual outputs; assignments not yet verified)

- Gamma doublets split by ~0.37 eV (mono) and ~0.38 eV (bulk).
- N(E_F): bulk 1.113, mono 1.985 states/eV per cell, with dos.x degauss = 0.02 Ry
  (~0.27 eV); smearing convergence NOT checked.
- Orbital character of the non-degenerate Gamma state not yet confirmed (projwfc/pp.x).
- Structures were not relaxed with these pseudopotentials (a, h from paper Table 1).
