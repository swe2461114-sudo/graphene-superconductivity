#!/usr/bin/env python3
"""Parameter-sensitivity experiment for the Allen-Dynes Tc (lab Step 7-3/7-4).

Each parameter is varied INDEPENDENTLY around the monolayer LiC6 reference
(lambda = 0.61, omega_log = 277.8 cm^-1, mu* = 0.115). This is a mathematical
sensitivity study; it does not show that such parameter combinations exist in
a real material (lambda and omega_log are physically coupled).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from calculate_tc import calculate_tc  # noqa: E402

LAM0, OMEGA0, MU0 = 0.61, 277.8, 0.115


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import pandas as pd

    root = Path(__file__).resolve().parents[1]
    results = root / "results" / "superconductivity"
    results.mkdir(parents=True, exist_ok=True)

    rows = []
    lams = np.round(np.arange(0.2, 1.5001, 0.1), 3)
    for lam in lams:
        rows.append(("lambda", lam, calculate_tc(lam, OMEGA0, MU0)))
    for omega in [100, 150, 200, 277.8, 350, 450, 600, 715.7]:
        rows.append(("omega_log_cm-1", omega, calculate_tc(LAM0, omega, MU0)))
    for mu in [0.08, 0.10, 0.115, 0.13, 0.15]:
        rows.append(("mu_star", mu, calculate_tc(LAM0, OMEGA0, mu)))
    df = pd.DataFrame(rows, columns=["varied", "value", "Tc_K"]).round(3)
    df.to_csv(results / "tc-sensitivity.csv", index=False)
    print(df.to_string(index=False))

    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    for ax, key, label, ref in [
        (axes[0], "lambda", "lambda", LAM0),
        (axes[1], "omega_log_cm-1", "omega_log (cm$^{-1}$)", OMEGA0),
        (axes[2], "mu_star", "mu*", MU0),
    ]:
        d = df[df["varied"] == key]
        ax.plot(d["value"], d["Tc_K"], "o-")
        ax.axvline(ref, color="gray", ls="--", lw=0.8, label="monolayer LiC$_6$ reference")
        ax.set_xlabel(label)
        ax.set_ylabel("Tc (K)")
        ax.legend()
    fig.suptitle("Allen-Dynes Tc sensitivity (one parameter varied at a time)")
    fig.tight_layout()
    fig.savefig(results / "tc-sensitivity.png", dpi=200)
    print("Saved", results / "tc-sensitivity.csv", "and tc-sensitivity.png")


if __name__ == "__main__":
    main()
