#!/usr/bin/env python3
"""Generate Quantum ESPRESSO inputs for bulk and monolayer LiC6.

INPUT-ONLY: this script never runs QE.

Values taken from the lab handout / paper (Profeta, Calandra, Mauri,
Nat. Phys. 8, 131 (2012), DOI 10.1038/nphys2181):
  LDA + norm-conserving PPs, ecutwfc = 65 Ry, monolayer SCF k-grid 14x14x1,
  a = 4.26 A (mono) / 4.29 A (bulk), h = 1.83 A, c = 20.0 A (mono, proposed) /
  2h = 3.66 A (bulk, alpha-alpha stacking), path Gamma-M-K-Gamma.

NOT specified by the handout -> must be passed explicitly (no hidden defaults):
  nbnd, smearing, degauss, conv_thr, NSCF/DOS grids, bulk SCF grid, path density.
"""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"
BOHR = 0.529177210903  # Angstrom per bohr
# Crystal (fractional) in-plane coordinates of the 6 carbon atoms (handout).
CARBON = [(1/3, 0), (1/3, 1/3), (0, 1/3), (2/3, 0), (2/3, 2/3), (0, 2/3)]
ECUTWFC = 65


def grid(text):
    parts = text.lower().replace("x", " ").split()
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("grid must look like 14x14x1")
    return " ".join(parts)


def build(name, a, c, h, args, scf_grid, nscf_grid):
    folder = BASE / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "tmp").mkdir(exist_ok=True)
    z_c = 0.5
    z_li = (z_c + h / c) % 1.0
    pos = "".join(f"C  {x:.10f} {y:.10f} {z_c:.10f}\n" for x, y in CARBON)
    pos += f"Li 0.0000000000 0.0000000000 {z_li:.10f}\n"

    def make(calc, kblock, extra_sys="", extra_el=""):
        return f"""&CONTROL
  calculation = '{calc}'
  prefix      = 'lic6'
  outdir      = './tmp'
  pseudo_dir  = '../pseudo'
  verbosity   = 'high'
/
&SYSTEM
  ibrav       = 4
  celldm(1)   = {a / BOHR:.8f}
  celldm(3)   = {c / a:.8f}
  nat         = 7
  ntyp        = 2
  ecutwfc     = {ECUTWFC}
  ecutrho     = {args.ecutrho}
  input_dft   = 'pz'
  occupations = 'smearing'
  smearing    = '{args.smearing}'
  degauss     = {args.degauss}
  nbnd        = {args.nbnd}
{extra_sys}/
&ELECTRONS
  conv_thr    = {args.conv_thr}
{extra_el}/
ATOMIC_SPECIES
C  12.011 C.pz-hgh.UPF
Li  6.94  Li.pz-s-hgh.UPF
ATOMIC_POSITIONS crystal
{pos}{kblock}"""

    auto = lambda g: f"K_POINTS automatic\n{g} 0 0 0\n"
    path = (f"K_POINTS crystal_b\n4\n"
            f"0.0 0.0 0.0 {args.path_n}\n"      # Gamma
            f"0.5 0.0 0.0 {args.path_n}\n"      # M
            f"0.3333333333 0.3333333333 0.0 {args.path_n}\n"  # K
            f"0.0 0.0 0.0 1\n")                 # Gamma
    (folder / "scf.in").write_text(make("scf", auto(scf_grid)))
    (folder / "bands.in").write_text(make("bands", path))
    (folder / "nscf.in").write_text(make("nscf", auto(nscf_grid)))
    (folder / "bands_pp.in").write_text(
        "&BANDS\n  prefix  = 'lic6'\n  outdir  = './tmp'\n"
        "  filband = 'lic6.bands.dat'\n/\n")
    (folder / "dos.in").write_text(
        "&DOS\n  prefix  = 'lic6'\n  outdir  = './tmp'\n"
        f"  degauss = {args.degauss}\n  fildos  = 'lic6.dos'\n/\n")
    print(f"Prepared: {folder}")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--nbnd", type=int, required=True)
    p.add_argument("--smearing", required=True, help="e.g. gaussian, mv, mp")
    p.add_argument("--degauss", required=True, help="Ry, e.g. 0.02")
    p.add_argument("--conv-thr", required=True, help="e.g. 1.0d-9")
    p.add_argument("--ecutrho", type=int, default=4 * ECUTWFC,
                   help="default = QE norm-conserving default 4*ecutwfc")
    p.add_argument("--nscf-grid", type=grid, required=True)
    p.add_argument("--bulk-scf-grid", type=grid, required=True)
    p.add_argument("--bulk-nscf-grid", type=grid, required=True)
    p.add_argument("--path-n", type=int, required=True,
                   help="k-points per segment of Gamma-M-K-Gamma")
    args = p.parse_args()
    build("mono-lic6", 4.26, 20.0, 1.83, args, "14 14 1", args.nscf_grid)
    build("bulk-lic6", 4.29, 3.66, 1.83, args, args.bulk_scf_grid, args.bulk_nscf_grid)
    print("NO CALCULATIONS EXECUTED. Review and approve inputs before running QE.")


if __name__ == "__main__":
    main()
