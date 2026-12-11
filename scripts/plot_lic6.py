#!/usr/bin/env python3
"""Plot LiC6 band structure and DOS from actual QE outputs (no invented data).

Bands: lic6.bands.dat.gnu, energies shifted by the SCF Fermi energy.
DOS:   lic6.dos, energies shifted by the EFermi in its header (NSCF).
The SCF and NSCF Fermi energies are printed and annotated for comparison.
"""
import re
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

SYSTEMS = [("bulk-lic6", "Bulk LiC$_6$"), ("mono-lic6", "Monolayer LiC$_6$")]
PATH_N = 40                      # k-points per segment, as used in bands.in
LABELS = ["$\\Gamma$", "M", "K", "$\\Gamma$"]
YLIM = (-4.0, 4.0)


def fermi_from_out(path, tag="scf"):
    text = path.read_text(errors="ignore")
    m = re.findall(r"the Fermi energy is\s+([-+\d.]+)", text)
    if not m:
        raise ValueError(f"No Fermi energy in {path}")
    return float(m[-1])


def read_bands(path):
    bands, cur = [], []
    for line in path.read_text().splitlines():
        if line.strip():
            cur.append([float(x) for x in line.split()[:2]])
        elif cur:
            bands.append(np.array(cur)); cur = []
    if cur:
        bands.append(np.array(cur))
    return bands


def read_dos(path):
    first = path.read_text().splitlines()[0]
    ef = float(re.search(r"EFermi\s*=\s*([-+\d.]+)", first).group(1))
    data = np.loadtxt(path)
    return data[:, 0], data[:, 1], ef


fig, axes = plt.subplots(2, 2, figsize=(10, 8), sharey=True,
                         gridspec_kw={"width_ratios": [3, 1]})
summary = []
for i, (system, title) in enumerate(SYSTEMS):
    folder = BASE / system
    ef_scf = fermi_from_out(folder / "scf.out")
    ef_nscf = fermi_from_out(folder / "nscf.out")
    bands = read_bands(folder / "lic6.bands.dat.gnu")
    e_dos, dos, ef_dos = read_dos(folder / "lic6.dos")

    ax = axes[i, 0]
    for b in bands:
        ax.plot(b[:, 0], b[:, 1] - ef_scf, color="tab:blue", lw=0.9)
    k = bands[0][:, 0]
    ticks = [k[j * PATH_N] for j in range(4)]
    ax.set_xticks(ticks); ax.set_xticklabels(LABELS)
    for t in ticks:
        ax.axvline(t, color="gray", lw=0.5)
    ax.axhline(0, color="red", ls="--", lw=0.8, label="Fermi level (SCF)")
    ax.set_xlim(k[0], k[-1]); ax.set_ylim(*YLIM)
    ax.set_ylabel("E - E$_F$ (eV)"); ax.set_title(title); ax.legend(loc="upper right")

    axd = axes[i, 1]
    axd.plot(dos, e_dos - ef_dos, color="tab:green", lw=0.9)
    axd.axhline(0, color="red", ls="--", lw=0.8)
    axd.set_xlabel("DOS (states/eV)"); axd.set_title("DOS (NSCF)")
    summary.append((system, ef_scf, ef_nscf, ef_dos))

fig.tight_layout()
out = RESULTS / "lic6-band-dos.png"
fig.savefig(out, dpi=200)
print("Saved", out)
for s, a, b, c in summary:
    print(f"{s}: E_F(SCF)={a:.4f} eV, E_F(NSCF)={b:.4f} eV, E_F(dos.x header)={c:.3f} eV")
