import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from calculate_tc import CM_TO_K, MU_STAR, calculate_tc  # noqa: E402


def test_monolayer_lic6_matches_handout():
    # Handout: lambda = 0.61, omega_log = 277.8 cm^-1, mu* = 0.115 -> ~8.17 K
    assert calculate_tc(0.61, 277.8) == pytest.approx(8.17, abs=0.02)
    assert abs(calculate_tc(0.61, 277.8) - 8.1) < 0.2


def test_matches_independent_formula():
    lam, omega = 0.61, 277.8
    expected = (omega * CM_TO_K / 1.2) * math.exp(
        -1.04 * (1 + lam) / (lam - MU_STAR * (1 + 0.62 * lam))
    )
    assert calculate_tc(lam, omega) == pytest.approx(expected)


def test_tc_increases_with_lambda():
    assert calculate_tc(0.7, 300) > calculate_tc(0.5, 300)


def test_tc_scales_linearly_with_omega():
    assert calculate_tc(0.6, 600) == pytest.approx(2 * calculate_tc(0.6, 300))


@pytest.mark.parametrize("lam,omega", [(0, 300), (-0.1, 300), (0.5, 0), (0.5, -1)])
def test_invalid_parameters_raise(lam, omega):
    with pytest.raises(ValueError):
        calculate_tc(lam, omega)


def test_formula_domain_error():
    # lambda <= mu*(1 + 0.62 lambda) -> denominator <= 0
    with pytest.raises(ValueError):
        calculate_tc(0.1, 300)
