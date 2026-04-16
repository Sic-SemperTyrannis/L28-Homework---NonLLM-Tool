# Calculate Different Fluid Properties Tool

## 1. Tool Name and Purpose
The **Calculate Different Fluid Properties** tool is an engineering-focused utility designed to compute heat transfer in fluids using thermodynamic principles. Given inputs such as density, specific heat, temperature range, volume, boiling point, and latent heat, the tool calculates total energy transfer, including phase change effects when crossing the boiling point. This makes it useful in real-world applications such as thermal system design, HVAC analysis, chemical processing, and general energy balance calculations.

---

## 2. Installation
This tool uses only standard Python libraries, so no additional dependencies are required for core functionality.

For testing, you may optionally install:
- `pytest`

Install pytest with:
```bash
pip install pytest
```
---

## 3. Usage Example
### To Import and Call

```
from tool import fluid_properties

result = fluid_properties(
    density=1000,          # kg/m^3 (water)
    specific_heat=4186,    # J/(kg·°C)
    initial_temp=20,       # °C
    final_temp=120,        # °C (crosses boiling point)
    volume=1,              # m^3
    boiling_temp=100,      # °C
    latent_heat=2260000    # J/kg
)

print(result)
```
### Expected Output
```
{
    "result": 2683480000.0,
    "unit": "J",
    "detail": "m=1000 kg, ΔT=100°C",
    "properties": {
        "mass (kg)": 1000.0,
        "temperature_change (°C)": 100.0,
        "boiling_point (°C)": 100,
        "energy_to_reach_boiling (J)": 334880000.0,
        "latent_heat_added (J)": 2260000000.0,
        "energy_after_boiling (J)": 83600000.0,
        "energy_per_volume (J/m^3)": 2683480000.0
    }
}
```

## Fitting Into SNAP Project
This tool will be integrated into the SNAP project as a callable function within a LangChain agent. The agent can dynamically invoke this function when users request thermodynamic or heat transfer calculations for a desired fluid, enabling real-time engineering analysis.