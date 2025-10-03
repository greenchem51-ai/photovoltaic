import numpy as np

# Default parameters
T_stc = 25.0           # Standard Test Condition reference temp (°C)
temp_coeff = -0.004    # Efficiency loss per °C above STC (e.g., -0.4%/°C)

def temp_loss_fraction(roof_temp, temp_coeff=temp_coeff, T_ref=T_stc):
    """Efficiency multiplier due to temperature."""
    deltaT = roof_temp - T_ref
    return 1.0 + temp_coeff * deltaT

def monofacial_eff(roof_temp, albedo, mono_reflect_factor=0.02):
    """Relative efficiency of monofacial PV at given roof temp & albedo."""
    return temp_loss_fraction(roof_temp) * (1.0 + mono_reflect_factor * albedo)

def bifacial_eff(roof_temp, albedo, bifaciality=0.7, view_factor=0.5):
    """Relative efficiency of bifacial PV at given roof temp & albedo."""
    return temp_loss_fraction(roof_temp) * (1.0 + bifaciality * albedo * view_factor)
