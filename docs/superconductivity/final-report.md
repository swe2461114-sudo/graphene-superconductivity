# Graphene Superconductivity Research

Reproduction exercise on bulk and monolayer LiC6 (educational capstone).
Legend: **[LIT]** value from the paper (via the lab handout), **[QE]** our own calculation,
**[NUM]** numerical reproduction using the paper's inputs. Items not computed are marked
"Not calculated".

## 1. Research Question
How does going from bulk LiC6 to monolayer LiC6 change the electronic structure (interlayer
state, density of states at E_F) and, through the paper's electron-phonon parameters,
the predicted critical temperature?

## 2. Reference Paper
Profeta, Calandra, Mauri, Nat. Phys. 8, 131 (2012), DOI 10.1038/nphys2181.
Table/figure numbers (Table 1, Figs. 2-5) are taken from the lab handout and were not
re-checked against the paper itself.

## 3. Human Hypotheses
No hypotheses were recorded before the simulation. Commit b86c8a2 ("written before the
simulation") contained only an empty question template. The student's Step 7-4 answers
were written AFTER seeing the Tc sweep output and are in analysis.md. This report makes
no claim that hypotheses preceded the calculations.

## 4. Computational Methods
- Quantum ESPRESSO, LDA (pz), norm-conserving HGH pseudopotentials: C.pz-hgh.UPF (Z=4),
  Li.pz-s-hgh.UPF (semicore, Z=3; differs from the handout's Li.pz-hgh.UPF). 27 valence electrons.
- ecutwfc = 65 Ry, ecutrho = 260 Ry, nbnd = 24, Marzari-Vanderbilt smearing,
  degauss = 0.02 Ry, conv_thr = 1e-10. Only ecutwfc/LDA come from the handout; the rest are
  unverified educational settings (convergence not tested).
- k-grids: mono SCF 14x14x1, NSCF 36x36x1; bulk SCF 12x12x12, NSCF 18x18x18;
  path Gamma-M-K-Gamma, 40 points per segment.
- Sequence (mono): SCF, bands, bands.x, projwfc.x, NSCF, dos.x. Bulk: SCF, bands, bands.x, NSCF, dos.x.
  Run with 14 MPI processes, OMP_NUM_THREADS=1, -nk 7.
- Scripts: prepare_lic6.py, plot_lic6.py, calculate_tc.py, simulate_tc_sweep.py; tests/test_tc.py.

## 5. Crystal Structures
- Monolayer: a = 4.26 A, c = 20.0 A (vacuum height is a handout proposal), Li 1.83 A above the carbon plane.
- Bulk: a = 4.29 A, c = 3.66 A. Li at the hollow site, 6 C + 1 Li = 7 atoms (sqrt3 x sqrt3 cell).
- Structures were not relaxed with these pseudopotentials (a, h from the paper's Table 1).

## 6. Electronic Band Structure
[QE] Figure: results/superconductivity/lic6-band-dos.png (E - E_F; Fermi level from SCF).
| Quantity | Bulk | Monolayer |
|---|---|---|
| SCF iterations | 8 | 12 |
| E_F SCF / NSCF (eV) | 8.5119 / 8.5153 | -1.0609 / -1.0615 |
| Gamma, E-E_F (eV) | -1.377 (x2), -0.995 (x2), +1.288 | -1.706 (x2), -1.340 (x2), -0.582 |
| M, E-E_F (eV, within 3 eV) | 0.439, 2.444 | 0.118, 1.710, 1.990 |
- Absolute E_F of the two cells are not comparable.
- Gamma states split into two doublets (about 0.38 eV bulk, 0.37 eV mono).
- Interlayer state (monolayer, Gamma, E-E_F = -0.582 eV): projwfc gives Li 2s 0.740, Li 2p(m=1)
  0.231 (sum 0.988). "Li-s dominated, interlayer-like" is an interpretation; atomic projection
  does not prove spatial location. The bulk counterpart (+1.288 eV, unoccupied at Gamma) was
  identified from energy/degeneracy and checked visually in lic6-band-dos.png (the band starts
  at about +1.3 eV at Gamma and does not cross E_F); no bulk projection was done.

## 7. Density of States
[QE] N(E_F): bulk 1.113, monolayer 1.985 states/eV per cell (ratio 1.78). dos.x EFermi matches
NSCF E_F (8.515 and -1.062 eV). Computed with degauss = 0.02 Ry (about 0.27 eV);
smearing convergence NOT checked. In the monolayer figure the DOS has a peak just above E_F (about +0.2 eV, read from the plot),
so N(E_F) is sensitive to smearing and to the exact E_F. N(E_F) alone does not determine Tc.

## 8. Phonon Analysis
[QE] Gamma-point phonons, monolayer only (ph.x, tr2_ph = 1e-14): 21 modes, all real,
min 70.97 and max 1429.77 cm-1. The lowest three (71.0, 81.6, 81.6 cm-1) are not close to zero
(structure not relaxed, ASR not applied; cause not determined). Gamma-only does not prove
dynamical stability. Bulk phonons and full dispersion: Not calculated.

## 9. Electron-Phonon Coupling
lambda and omega_log: **Not calculated** (needs a q-mesh and elph.x). [LIT] values used in
Section 10: bulk lambda 0.33, omega_log 715.7 cm-1; monolayer lambda 0.61, omega_log 277.8 cm-1.

## 10. Critical Temperature Calculation
Simplified Allen-Dynes (f1 = f2 = 1), mu* = 0.115 (paper value, not tuned). [NUM] results use the
paper's lambda and omega_log; they are NOT independent EPC results.
| Material | lambda | omega_log (cm-1) | Tc paper (K) | Tc Python (K) | abs diff (K) |
|---|---|---|---|---|---|
| Bulk CaC6 | 0.68 | 284.3 | 11.5 | 11.575 | 0.075 |
| Mono CaC6 | 0.40 | 309.9 | 1.4 | 1.272 | 0.128 |
| Bulk LiC6 | 0.33 | 715.7 | 0.9 | 0.625 | 0.275 |
| Mono LiC6 | 0.61 | 277.8 | 8.1 | 8.165 | 0.065 |
Unit tests: 9 passed. One-parameter sensitivity study: results/superconductivity/tc-sensitivity.csv
(mathematical only; lambda and omega_log are coupled in real materials).

## 11. Comparison with the Reference Paper
- Tc: our Python values reproduce the handout's table (monolayer LiC6 8.165 vs 8.1 K).
  Largest difference: bulk LiC6, 0.275 K; cause not investigated.
- Interlayer state: in our results the non-degenerate Gamma state lies below E_F in the monolayer
  (-0.582 eV) and above E_F in the bulk (+1.288 eV), qualitatively as the handout describes.
- Dirac point: handout quotes about -1.56 eV (monolayer). We find two doublets at -1.706 and
  -1.340 eV (mean -1.523 eV). That the mean corresponds to the Dirac point is unverified; the
  pseudopotentials differ from the paper's.
- Electronic structure and phonons were not compared quantitatively with the paper's figures.

## 12. Limitations
- Li semicore pseudopotential instead of the handout's.
- Unverified settings: nbnd, smearing, degauss, conv_thr, NSCF grids, vacuum height, ecutrho.
  No convergence tests; no structural relaxation.
- Gamma-only phonons (monolayer); acoustic modes at 71-82 cm-1.
- lambda, omega_log, our own Tc: Not calculated.
- Bulk Gamma state character not verified by projection.

## 13. Human-AI Discovery Process
- Commits 4d35a9c and 17d3217 are named as student answers but contained templates only; the
  AI wrongly told the student that the hypotheses had been committed before the simulation,
  and this was corrected when the files were inspected.
- Step 7-4 answers (analysis.md) were written by the student after the sweep. The AI reviewed them
  and pointed out errors: where the Tc increments peak (lambda about 0.8), the large-lambda limit of
  the exponent, a wrong numeric cap (75-100 K, corrected to about 109 K), and wording that implied
  prior expectation. The student revised the text.
- AI-generated scripts were checked by running them. dos.x was launched twice before NSCF finished
  (the AI had put the commands in one block); the invalid DOS was detected because EFermi equalled the
  SCF value, deleted, and rerun after NSCF completed.
- The inputs were checked by an OpenClaw agent, which prepared calculation-manifest.json
  (status proposed_pending_human_approval, qe_executed false). No QE job was run by the agent;
  the student started the QE runs manually afterwards, which counts as the approval
  (the manifest itself was not updated to 'approved').
- Li2C6 (Li on both sides, reported 17-18 K in the handout) is already studied in the literature and
  is not claimed as a new prediction.

## 14. Future Research
Convergence tests (smearing, cutoff, k-grid, vacuum), structural relaxation, q-mesh phonons and elph.x to obtain
our own lambda and omega_log, bulk projections, Li2C6 and CaC6. See wiki/superconductivity/future-research.md.

## 15. Conclusion
The electronic structure of bulk and monolayer LiC6 was calculated and shows, qualitatively, an interlayer-like
Li-s state that is occupied at Gamma in the monolayer and empty in the bulk, with a higher N(E_F) in the monolayer.
The Allen-Dynes Tc values were reproduced numerically from the paper's lambda and omega_log. Phonon-mediated
coupling was not computed, so no first-principles Tc is claimed. Open items are listed in Section 12.

## References
1. G. Profeta, M. Calandra, F. Mauri, Nat. Phys. 8, 131 (2012), DOI 10.1038/nphys2181.
2. P. Giannozzi et al., J. Phys.: Condens. Matter 21, 395502 (2009) (Quantum ESPRESSO).
3. C. Hartwigsen, S. Goedecker, J. Hutter, Phys. Rev. B 58, 3641 (1998) (HGH pseudopotentials).
4. P. B. Allen, R. C. Dynes, Phys. Rev. B 12, 905 (1975).
5. Lab handout: AI Capstone Project, Graphene Superconductivity (4 Dec 2026).
