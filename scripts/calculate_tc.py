#!/usr/bin/env python3
"""Simplified Allen-Dynes critical temperature (f1 = f2 = 1).

Tc = (omega_log / 1.2) * exp[ -1.04 (1 + lambda) / (lambda - mu* (1 + 0.62 lambda)) ]

NUMERICAL REPRODUCTION ONLY: lambda and omega_log are the values reported in
the reference paper (Profeta, Calandra, Mauri, Nat. Phys. 8, 131 (2012),
DOI 10.1038/nphys2181). They are NOT results of our own electron-phonon
calculation. mu* is the paper's value and must not be tuned to match Tc.
"""
import math
from pathlib import Path

CM_TO_K = 1.438776877
MU_STAR = 0.115


def calculate_tc(lam, omega_cm, mu=MU_STAR):
    """Return Tc in Kelvin from lambda, omega_log (cm^-1) and mu*."""
    if lam <= 0 or omega_cm <= 0:
        raise ValueError("Invalid physical parameters")
    omega_kelvin = omega_cm * CM_TO_K
    denominator = lam - mu * (1 + 0.62 * lam)
    if denominator <= 0:
        raise ValueError("Formula outside valid domain")
    exponent = -1.04 * (1 + lam) / denominator
    return omega_kelvin / 1.2 * math.exp(exponent)


# (name, lambda, omega_log in cm^-1, paper Tc in K) as given in the lab handout.
MATERIALS = [
    ("Bulk CaC6", 0.68, 284.3, 11.5),
    ("Mono CaC6", 0.40, 309.9, 1.4),
    ("Bulk LiC6", 0.33, 715.7, 0.9),
    ("Mono LiC6", 0.61, 277.8, 8.1),
]


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import pandas as pd

    root = Path(__file__).resolve().parents[1]
    results = root / "results" / "superconductivity"
    results.mkdir(parents=True, exist_ok=True)

    rows = []
    for name, lam, omega, tc_paper in MATERIALS:
        tc = calculate_tc(lam, omega)
        rows.append({
            "material": name, "lambda": lam, "omega_log_cm-1": omega,
            "Tc_paper_K": tc_paper, "Tc_python_K": round(tc, 3),
            "abs_diff_K": round(abs(tc - tc_paper), 3),
        })
    df = pd.DataFrame(rows)
    df.to_csv(results / "tc-comparison.csv", index=False)
    print(df.to_string(index=False))

    fig, ax = plt.subplots(figsize=(7, 4.5))
    x = range(len(df))
    w = 0.38
    ax.bar([i - w / 2 for i in x], df["Tc_paper_K"], w, label="Paper")
    ax.bar([i + w / 2 for i in x], df["Tc_python_K"], w, label="Python (Allen-Dynes)")
    ax.set_xticks(list(x))
    ax.set_xticklabels(df["material"])
    ax.set_ylabel("Tc (K)")
    ax.set_title("Tc from paper's lambda and omega_log (numerical reproduction)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(results / "tc-comparison.png", dpi=200)
    print("Saved", results / "tc-comparison.csv", "and tc-comparison.png")


if __name__ == "__main__":
    main()
