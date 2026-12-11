# Step 7-4 analysis

STATUS: student answers NOT yet written. Numerical data are in
results/superconductivity/tc-sensitivity.csv.

1. Is Tc linear in lambda?
2. What happens near lambda = 1.0?
3. Does Tc always rise when omega_log falls?
4. Do lambda and omega_log change independently in a real material?
5. How does structural stability affect Tc?

## My answers (written 2026-12-11, after seeing the sweep)
1. **Is Tc linear in lambda?** No, it is non-linear. At small coupling ($\lambda = 0.2 \rightarrow 0.3$), $T_c$ rises very slowly from $0.000\text{ K}$ to $0.086\text{ K}$, then accelerates steeply between $\lambda = 0.4$ ($1.141\text{ K}$) and $\lambda = 1.0$ ($25.846\text{ K}$), and finally begins to bend/flatten at higher $\lambda > 1.0$ because the denominator $(\lambda - \mu^*(1 + 0.62\lambda))$ grows.
2. **What happens near lambda = 1.0?** Around $\lambda = 1.0$, $T_c$ reaches $25.846\text{ K}$ (more than triple the monolayer $\text{LiC}_6$ reference of $8.165\text{ K}$ at $\lambda = 0.61$). Beyond $\lambda \approx 1.0$, the incremental gain per $+0.1$ step in $\lambda$ starts decreasing ($+4.10\text{ K}$, $+3.81\text{ K}$, $+3.53\text{ K}$, $+3.26\text{ K}$, $+3.01\text{ K}$), showing diminishing returns in the simplified Allen-Dynes formula.
3. **Does Tc always rise when omega_log falls?** No, the exact opposite occurs when other parameters are fixed: $T_c$ scales linearly with $\omega_{\text{log}}$ ($T_c \propto \omega_{\text{log}}$), so when $\omega_{\text{log}}$ falls from $277.8\text{ cm}^{-1}$ to $100\text{ cm}^{-1}$, $T_c$ drops proportionally from $8.165\text{ K}$ to $2.939\text{ K}$.
4. **Do lambda and omega_log change independently in a real material?** No, they are physically coupled because $\lambda \propto \frac{N(E_F)\langle I^2 \rangle}{M\omega^2}$. Softening phonon frequencies (lowering $\omega_{\text{log}}$) typically increases $\lambda$, creating a competing effect where $\omega_{\text{log}}$ lowers the prefactor while $\lambda$ boosts the exponential factor.
5. **How does structural stability affect Tc?** Pushing $\lambda$ very high via extreme phonon softening ($\omega \rightarrow 0$) drives the crystal lattice toward dynamic instability (imaginary phonon frequencies, $\omega^2 < 0$), causing a structural phase transition or decomposition before an arbitrarily high $T_c$ can be realized. In our $\Gamma$-point phonon calculation for monolayer $\text{LiC}_6$, all 21 modes are real (minimum $71.0\text{ cm}^{-1}$), showing no $\Gamma$-point instability, though full Brillouin-zone stability was not checked.

## Hypothesis vs. Simulation Comparison
- **Matched:** Correctly expected $T_c$ to increase with $\lambda$ and decrease as Coulomb pseudopotential $\mu^*$ increases ($11.680\text{ K}$ at $\mu^*=0.08$ down to $5.240\text{ K}$ at $\mu^*=0.15$).
- **Difference / Key insight:** Varying parameters independently in a mathematical sweep shows linear scaling with $\omega_{\text{log}}$ and unbounded growth with $\lambda$, whereas in real materials phonon softening couples $\lambda$ and $\omega_{\text{log}}$ and limits $T_c$ via lattice stability.
