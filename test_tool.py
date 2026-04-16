# test_tool.py

import pytest
from tool import fluid_properties


def test_happy_path():
    """
    Typical valid inputs (no phase change).
    """
    result = fluid_properties(
        density=1000,          # kg/m^3 (water)
        specific_heat=4186,    # J/(kg·°C)
        initial_temp=20,       # °C
        final_temp=30,         # °C
        volume=1,              # m^3
        boiling_temp=100,      # °C
        latent_heat=2260000    # J/kg
    )

    expected_Q = 1000 * 4186 * 10

    assert result["result"] == expected_Q
    assert result["unit"] == "J"


def test_edge_case():
    """
    Edge case: no temperature change (ΔT = 0)
    """
    result = fluid_properties(
        density=1000,
        specific_heat=4186,
        initial_temp=50,
        final_temp=50,   # no change
        volume=1,
        boiling_temp=100,
        latent_heat=2260000
    )

    assert result["result"] == 0
    assert result["properties"]["temperature_change (°C)"] == 0


def test_invalid_input_raises():
    """
    Invalid input: negative density should raise ValueError
    """
    with pytest.raises(ValueError):
        fluid_properties(
            density=-1000,   # invalid
            specific_heat=4186,
            initial_temp=20,
            final_temp=30,
            volume=1,
            boiling_temp=100,
            latent_heat=2260000
        )