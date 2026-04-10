import pytest
import math
from calculate_dv import calculate_delta_v

def test_orbital_mechanics_values():
    # Test values based on mathematical derivation
    # Initial: 300 km LEO, Final: 35786 km GEO, Inclination Change: 28.5 deg
    dv1, dv2, total_dv = calculate_delta_v(300, 35786, 28.5)
    
    # Expected approximate values derived analytically:
    # v1 ≈ 7.7258 km/s
    # v_tp ≈ 10.1506 km/s -> dv1 = 10.1506 - 7.7258 ≈ 2.4248 km/s
    # v_ta ≈ 1.608 km/s
    # v2 ≈ 3.0747 km/s
    # cos(28.5) ≈ 0.8788
    # dv2 = sqrt(1.608^2 + 3.0747^2 - 2(1.608)(3.0747)(0.8788)) ≈ 1.830 km/s
    # total_dv ≈ 4.255 km/s
    
    assert math.isclose(dv1, 2.4248, rel_tol=1e-3)
    assert math.isclose(dv2, 1.830, rel_tol=1e-3)
    assert math.isclose(total_dv, 4.255, rel_tol=1e-3)
