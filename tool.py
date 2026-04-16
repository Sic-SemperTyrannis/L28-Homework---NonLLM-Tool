# tool.py
# -------------------------------------------------------
# Tool Name : Calculate Diffrent Fluid Properties
# Domain : Engineering
# Description: Takes a few fluid properties and extrapolate other properties for thermodynamics calculations
# Usage : See README.md for a sample call.
# -------------------------------------------------------
def fluid_properties(
    density: float,
    specific_heat: float,
    initial_temp: float,
    final_temp: float,
    volume: float,
    boiling_temp: float,
    latent_heat: float
) -> dict[str, float | str | dict[str, float]]:
    """
    Calculates heat transfer for a fluid, including sensible heating and phase change effects.

    Args:
        density (float): Fluid density in kg/m^3. Must be > 0.
        specific_heat (float): Specific heat capacity in J/(kg·°C). Must be > 0.
        initial_temp (float): Initial temperature of the fluid in °C.
        final_temp (float): Final temperature of the fluid in °C.
        volume (float): Volume of the fluid in m^3. Must be > 0.
        boiling_temp (float): Boiling temperature of the fluid in °C.
        latent_heat (float): Latent heat of vaporization in J/kg. Must be ≥ 0.

    Returns:
        dict: {
            "result": float,  # Total heat transfer (Joules)
            "unit": "J",
            "detail": str,
            "properties": {
                "mass (kg)": float,
                "temperature_change (°C)": float,
                "boiling_point (°C)": float,
                "energy_to_reach_boiling (J)": float,
                "latent_heat_added (J)": float,
                "energy_after_boiling (J)": float,
                "energy_per_volume (J/m^3)": float
            }
        }

    Raises:
        ValueError:
            - If any input is not numeric
            - If density, specific_heat, or volume are non-positive
            - If latent_heat is negative
            - If any temperature is below absolute zero (-273.15 °C)
    """

    # --- Input Validation ---
    inputs = [density, specific_heat, initial_temp, final_temp,
              volume, boiling_temp, latent_heat]

    if not all(isinstance(x, (int, float)) for x in inputs):
        raise ValueError("All inputs must be numeric.")

    if density <= 0:
        raise ValueError("Density must be > 0.")

    if specific_heat <= 0:
        raise ValueError("Specific heat must be > 0.")

    if volume <= 0:
        raise ValueError("Volume must be > 0.")

    if latent_heat < 0:
        raise ValueError("Latent heat cannot be negative.")

    if boiling_temp < -273.15 or initial_temp < -273.15 or final_temp < -273.15:
        raise ValueError("Temperature cannot be below absolute zero (-273.15 °C).")

    if initial_temp == final_temp:
        return {
            "result": 0,
            "unit": "J",
            "detail": "No temperature change → heat transfer is zero.",
            "properties": {
                "mass (kg)": density * volume,
                "temperature_change (°C)": 0,
                "boiling_point (°C)": boiling_temp,
                "energy_to_reach_boiling (J)": 0,
                "latent_heat_added (J)": 0,
                "energy_after_boiling (J)": 0,
                "energy_per_volume (J/m^3)": 0
            }
        }

    # --- Core Logic ---
    mass = density * volume
    delta_T = final_temp - initial_temp

    Q = 0
    Q_to_boil = 0
    latent_energy = 0
    Q_after_boil = 0

    # Case 1: Entirely below boiling
    if final_temp <= boiling_temp:
        Q = mass * specific_heat * delta_T

    # Case 2: Crosses boiling point
    elif initial_temp < boiling_temp < final_temp:
        Q_to_boil = mass * specific_heat * (boiling_temp - initial_temp)
        latent_energy = mass * latent_heat
        Q_after_boil = mass * specific_heat * (final_temp - boiling_temp)
        Q = Q_to_boil + latent_energy + Q_after_boil

    # Case 3: Entirely above boiling
    else:
        Q = mass * specific_heat * delta_T

    energy_per_volume = Q / volume

    return {
        "result": Q,
        "unit": "J",
        "detail": f"m={mass} kg, ΔT={delta_T}°C",
        "properties": {
            "mass (kg)": mass,
            "temperature_change (°C)": delta_T,
            "boiling_point (°C)": boiling_temp,
            "energy_to_reach_boiling (J)": Q_to_boil,
            "latent_heat_added (J)": latent_energy,
            "energy_after_boiling (J)": Q_after_boil,
            "energy_per_volume (J/m^3)": energy_per_volume
        }
    }
