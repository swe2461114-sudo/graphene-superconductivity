# Research proposal

Author: Ariunbayar, swe2461114
Repository: https://github.com/swe2461114-sudo/AI

## Problem
Quantum ESPRESSO calculations are easy to run incorrectly and hard to reproduce:
input parameters get changed silently, pseudopotentials are not tracked, and an AI
agent that can run shell commands may execute calculations or invent results without
review. This project builds an approval-gated, AI-assisted workflow that prepares,
runs and documents graphene band-structure and DOS calculations so that every result
is traceable to its inputs.

## Question
Can an AI-managed QE workflow reproduce graphene's K-point Dirac crossing and a DOS minimum near E_F?

## Users
- Student researcher: prepares inputs, approves runs, writes the report.
- Instructor/reviewer: checks that results are reproducible and not fabricated.
- AI agent (OpenClaw "graphene"): prepares inputs and reports status, but never runs QE without approval.

## User story
As a student researcher, I want the agent to prepare a validated calculation
manifest and wait for my approval before running Quantum ESPRESSO, so that every
reported result can be traced to approved inputs and real QE output.

## Study structure
Reference: QE-SSP example (references/QE-SSP/gr), ibrav = 4, nat = 2, ecutwfc = 40 Ry,
SCF k-mesh 12x12x1, DOS NSCF k-mesh 48x48x1.
- Cell / lattice parameters: ibrav = 4 (hexagonal), a = 2.4639055825 Angstrom, c = 15.0 Angstrom
- Atom positions (crystal coordinates): C 0.333333333 0.666666666 0.500000000; C 0.666666666 0.333333333 0.500000000 (nat = 2, ntyp = 1)
- Vacuum (c): c = 15.0 Angstrom cell height; the layer sits at z = 0.5 in crystal coordinates
- Pseudopotential: C.pbe-n-rrkjus_psl.0.1.UPF
- PP SHA-256: 327c92c4a18b42c99135fef8b91e413e5aef4b4cf8c22aaadb869857f926d151
  (recorded in docs/pseudopotential-sha256.txt)

## Acceptance criteria
1. Given the original QE-SSP inputs, the system records structure, PP filename and
   SHA-256 hash, and refuses to proceed if the hash differs from the recorded value.
2. Given a prepared manifest, no QE job starts until the researcher approves the
   exact manifest hash; unapproved or modified manifests are rejected.
3. Given a finished run, the system marks it successful only if the QE output
   contains "JOB DONE"; otherwise it is marked failed and no plots are produced.
4. Plots (bands on Gamma-K-M-Gamma and DOS) are generated only from actual QE
   output files, and the report links each figure to its input and output paths.

## Evidence-based success criteria
- [ ] Original structure and PP are traceable
- [ ] SCF job terminates with JOB DONE and energy is recorded
- [ ] Cutoff/k-grid convergence tables with fixed other settings
- [ ] Band diagram on Γ–K–M–Γ from original QE data
- [ ] DOS on dense uniform mesh from original QE data
- [ ] Report links inputs, outputs, figures, and literature
- [ ] All agent shell executions require researcher approval

## Implementation scope
In scope: environment setup (Lab 0); input validation and manifest generation;
approval-gated SCF, bands and DOS runs; convergence input generation and tables;
plots from real QE output; reproducibility notes, wiki entries and final report.
Tools: OpenClaw, Telegram, Quantum ESPRESSO, Python, Git/GitHub.

## Individual software engineering extension
Input validator and manifest checker (Python, with pytest tests): reads the QE
input files, checks required parameters (ecutwfc, k-points, pseudopotential,
prefix/outdir), verifies the PP hash, writes manifest.json with a SHA-256 of all
inputs, and fails if inputs change after approval.

## Out of scope
No claim of new material discovery; no artificial bandgap for pristine graphene; no unverified reproduction of experimental ARPES overlay.
