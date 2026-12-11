# Research results summary
See results/superconductivity/ (copies of raw outputs, SHA-256 files, figures) and
docs/superconductivity/final-report.md.
- [QE] Electronic structure of bulk and monolayer: done ([[bulk-lic6]], [[monolayer-lic6]]).
- [QE] Gamma projection, monolayer only: [[interlayer-state]].
- [QE] Gamma phonons, monolayer only: [[phonon]].
- [NUM] Tc: [[critical-temperature]].
## Failed or discarded experiments (kept on purpose)
- First pw.x run (default threading) interrupted after ~84 s; OMP_NUM_THREADS=1 with mpirun -np 14 -nk 7 used afterwards.
- A mono NSCF run was interrupted at k-point 3 of 19 and rerun.
- dos.x was started twice before NSCF finished; the DOS was invalid (EFermi equal to the SCF value), deleted, and rerun after NSCF completed.
## Unverified settings
nbnd, smearing, degauss, conv_thr, NSCF grids, vacuum height; Li semicore pseudopotential. See docs/superconductivity/deviations.md.
Related: [[index]], [[future-research]]
