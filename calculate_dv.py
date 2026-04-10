import math

# Constants
MU = 398600.0  # Earth's standard gravitational parameter in km^3/s^2
R_E = 6378.0   # Earth's radius in km

def calculate_delta_v(h1_km, h2_km, inclination_change_deg):
    """
    Calculates the delta-v for a transfer from a circular orbit to another
    circular orbit with an inclination change at apogee.
    
    Args:
        h1_km: Initial orbit altitude in km
        h2_km: Final orbit altitude in km
        inclination_change_deg: Inclination change in degrees
        
    Returns:
        tuple: (delta_v1, delta_v2, total_delta_v) in km/s
    """
    # 1. Orbital Radii
    r1 = R_E + h1_km
    r2 = R_E + h2_km
    
    # 2. Transfer Orbit Semi-Major Axis
    a_t = (r1 + r2) / 2.0
    
    # 3. Velocities
    v1 = math.sqrt(MU / r1)
    v_tp = math.sqrt(MU * (2.0 / r1 - 1.0 / a_t))
    v_ta = math.sqrt(MU * (2.0 / r2 - 1.0 / a_t))
    v2 = math.sqrt(MU / r2)
    
    # 4. Delta-V Calculations
    # Burn 1: LEO to Transfer Orbit (perigee kick)
    dv1 = v_tp - v1
    
    # Burn 2: Transfer Orbit to GEO (circularization + inclination change)
    delta_i_rad = math.radians(inclination_change_deg)
    dv2 = math.sqrt(v_ta**2 + v2**2 - 2 * v_ta * v2 * math.cos(delta_i_rad))
    
    total_dv = dv1 + dv2
    
    return dv1, dv2, total_dv

if __name__ == "__main__":
    dv1, dv2, dv_total = calculate_delta_v(300, 35786, 28.5)
    print(f"LEO to Transfer Orbit Delta-V (dv1): {dv1:.4f} km/s")
    print(f"Transfer Orbit to GEO Delta-V (dv2): {dv2:.4f} km/s")
    print(f"Total Delta-V: {dv_total:.4f} km/s")