# LiC6: electronic structure and Tc reproduction (draft)

## 1. Setup
- QE, LDA (pz), HGH norm-conserving; C.pz-hgh.UPF (Z=4), Li.pz-s-hgh.UPF
  (semicore, Z=3; deviates from the handout's Li.pz-hgh.UPF). 27 valence electrons.
- Monolayer: a = 4.26 A, c = 20.0 A, Li at 1.83 A above the carbon plane (hollow site).
  Bulk: a = 4.29 A, c = 3.66 A. 7 atoms per cell (sqrt3 x sqrt3 supercell, 6 C + 1 Li).
- ecutwfc = 65 Ry, ecutrho = 260 Ry, nbnd = 24, Marzari-Vanderbilt smearing,
  degauss = 0.02 Ry, conv_thr = 1e-10 (unverified educational settings).
- k-grids: mono SCF 14x14x1, NSCF 36x36x1; bulk SCF 12x12x12, NSCF 18x18x18;
  path Gamma-M-K-Gamma, 40 points per segment.

## 2. Electronic structure results (from actual outputs)
| Quantity | Bulk | Monolayer |
|---|---|---|
| SCF iterations | 8 | 12 |
| E_F (SCF) | 8.5119 eV | -1.0609 eV |
| E_F (NSCF) | 8.5153 eV | -1.0615 eV |
| N(E_F), states/eV per cell | 1.113 | 1.985 |
| Gamma, E-E_F (eV) | -1.377 (x2), -0.995 (x2), +1.288 | -1.706 (x2), -1.340 (x2), -0.582 |
| M, E-E_F (eV), |E-E_F|<3 | 0.439, 2.444 | 0.118, 1.710, 1.990 |

Notes:
- Absolute E_F values of the two cells are not comparable; bands are plotted as E - E_F.
- The Gamma states split into two doublets, ~0.38 eV (bulk) and ~0.37 eV (mono).
- Monolayer non-degenerate Gamma state (E-E_F = -0.582 eV): projwfc gives Li 2s 0.740,
  Li 2p(m=1) 0.231 (sum 0.988). Atomic projection alone does not prove it is an
  interlayer state; "Li-s dominated, interlayer-like" is an interpretation.
- The corresponding bulk state is at +1.288 eV (unoccupied at Gamma) while in the
  monolayer it is below E_F at Gamma. Band assignment between k-points was read from
  the figure and not verified by projection (no projwfc run for bulk).
- N(E_F) ratio mono/bulk = 1.78. N(E_F) alone does not determine Tc.
- N(E_F) uses degauss = 0.02 Ry (~0.27 eV); smearing convergence NOT checked.

## 3. Tc (Allen-Dynes, simplified f1 = f2 = 1, mu* = 0.115)
lambda and omega_log are the PAPER's values, not our own calculation ("Not calculated").
| Material | lambda | omega_log (cm-1) | Tc paper (K) | Tc Python (K) | |diff| (K) |
|---|---|---|---|---|---|
| Bulk CaC6 | 0.68 | 284.3 | 11.5 | 11.575 | 0.075 |
| Mono CaC6 | 0.40 | 309.9 | 1.4 | 1.272 | 0.128 |
| Bulk LiC6 | 0.33 | 715.7 | 0.9 | 0.625 | 0.275 |
| Mono LiC6 | 0.61 | 277.8 | 8.1 | 8.165 | 0.065 |
Cause of the largest difference (bulk LiC6) is not investigated.

## 4. Gamma-point phonons (monolayer, optional)
- 21 frequencies, all real: min 70.97, max 1429.77 cm-1.
- Lowest three (71.0, 81.6, 81.6 cm-1) are not ~0: structure not relaxed with these
  pseudopotentials and ASR not applied (cause not determined).
- Gamma-only result does not prove dynamical stability. lambda, omega_log not computed.

## 5. Sensitivity study (mathematical only)
See results/superconductivity/tc-sensitivity.csv. Parameters varied one at a time
around the monolayer reference; lambda and omega_log are physically coupled in real
materials, so these are not predictions for real materials.

## 6. Human-AI validation record
- Commit b86c8a2 ("written before the simulation") contained only an empty question
  template. Commits 4d35a9c and 17d3217 were named as answers but contained templates.
- Step 7-4 answers are in docs/superconductivity/analysis.md, written by the student on
  2026-12-11 AFTER viewing the Tc sweep results. The AI reviewed
  them and pointed out errors: where the Tc increments peak (lambda ~0.8, not 1.0), the
  lambda -> infinity limit of the exponent, a wrong numeric cap (75-100 K, corrected to
  ~109 K), and wording that implied prior expectation. The student revised the text.
  No claim is made that hypotheses preceded the simulation.
- AI-generated scripts were checked by running them; outputs were compared with the
  handout table (calculate_tc.py) and with file contents (SCF/NSCF/DOS consistency:
  dos.x EFermi matches NSCF E_F).
- One invalid DOS run (dos.x launched before NSCF finished) was detected by the
  E_F mismatch, deleted, and rerun after NSCF completed.

## 7. Deviations and open items
See deviations.md. Not done: smearing/cutoff/vacuum convergence, structural
relaxation, q-mesh phonons, electron-phonon coupling.
- Li semicore pseudopotential (Li.pz-s-hgh.UPF) instead of the handout's Li.pz-hgh.UPF.
- Unverified educational settings: nbnd, smearing, degauss, conv_thr, NSCF grids.
- Not done: lambda and omega_log calculation (Tc uses the paper's values),
  full-BZ phonon stability (Gamma only).
- Acoustic modes at Gamma are 71-82 cm-1 (not ~0); cause not determined.
