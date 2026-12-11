# Allen-Dynes formula (simplified, f1 = f2 = 1)
Tc = (omega_log/1.2) exp[-1.04(1+lambda)/(lambda - mu*(1+0.62 lambda))], mu* = 0.115 (paper value; never tuned).
omega_log converted with 1 cm-1 = 1.438777 K. Implementation: scripts/calculate_tc.py; tests: tests/test_tc.py (9 passed).
Properties from tc-sensitivity.csv (one parameter at a time, mathematical study only):
- Tc is proportional to omega_log at fixed lambda.
- Tc increases with lambda; largest 0.1-step gain is 0.7->0.8 (+4.67 K), then it slows.
- As lambda -> infinity the exponent tends to -1.04/(1-0.62 mu*) = about -1.12, so this simplified form saturates (about 109 K for omega_log = 277.8); full Allen-Dynes has f1, f2 corrections.
- Tc decreases with mu*.
Related: [[critical-temperature]], [[electron-phonon-coupling]]
