"""
-----------------------------------------------------------------------
ASSIGNMENT 10B: SPRINT 3 - REFACTORING & DATA ACCOUNTABILITY
Project: Flammen Rides Unicycles v3.1.1 [changing version numbering scheme]
Module: Product catalog loading and validation
Entry point: main.py
-----------------------------------------------------------------------
"""

import json
from pathlib import Path
from typing import Any

if __package__:
    from .pos_defaults import US_STATE_CODES
else:
    from pos_defaults import US_STATE_CODES

DEFAULT_CATALOG_FILE = Path(__file__).with_name("product_catalog.json")
DEFAULT_STATE_TAX_RATES_FILE = Path(__file__).with_name("state_sales_tax.json")
_CATALOG: dict[str, Any] | None = None

_REQUIRED_CATALOG_KEYS = (
    "UNICYCLE_BRANDS",
    "TIRE_OPTIONS",
    "SADDLE_OPTIONS",
    "SEAT_POST_OPTIONS",
    "CLAMP_STYLES",
    "RIM_OPTIONS",
    "CRANK_OPTIONS",
    "PEDAL_OPTIONS",
    "BRAKE_OPTIONS",
    "AVAILABLE_RIM_COLORS",
    "SADDLE_CUSHION_COLORS",
    "SADDLE_LEATHER_COLORS",
    "CLAMP_COLORS",
)


def load_catalog(catalog_file: Path = DEFAULT_CATALOG_FILE) -> dict[str, Any]:
    """Load and validate the product catalog from a JSON file."""
    try:
        with catalog_file.open(encoding="utf-8") as file:
            catalog = json.load(file)

        if not isinstance(catalog, dict):
            raise ValueError(f"{catalog_file.name} must contain a JSON object.")

        missing_keys = [key for key in _REQUIRED_CATALOG_KEYS if key not in catalog]
        if missing_keys:
            raise ValueError(
                f"{catalog_file.name} is missing catalog sections: "
                + ", ".join(missing_keys)
            )
        return catalog
    except (OSError, ValueError) as exc:
        raise RuntimeError(f"Could not load {catalog_file.name}: {exc}") from exc


def get_catalog() -> dict[str, Any]:
    """Return the cached product catalog, loading it on first access."""
    global _CATALOG
    if _CATALOG is None:
        _CATALOG = load_catalog()
    return _CATALOG


def load_state_tax_rates(
    tax_rates_file: Path = DEFAULT_STATE_TAX_RATES_FILE,
) -> dict[str, float]:
    """Load and validate state-level tax rates from a JSON file."""
    try:
        with tax_rates_file.open(encoding="utf-8") as file:
            rates = json.load(file)

        if not isinstance(rates, dict):
            raise ValueError(f"{tax_rates_file.name} must contain a JSON object.")

        missing_states = sorted(US_STATE_CODES - rates.keys())
        unknown_states = sorted(rates.keys() - US_STATE_CODES)
        invalid_rates = sorted(
            state
            for state, rate in rates.items()
            if isinstance(rate, bool)
            or not isinstance(rate, (int, float))
            or not 0 <= rate <= 1
        )
        problems = []
        if missing_states:
            problems.append(f"missing rates for {', '.join(missing_states)}")
        if unknown_states:
            problems.append(f"unknown state codes: {', '.join(unknown_states)}")
        if invalid_rates:
            problems.append(f"invalid rates for {', '.join(invalid_rates)}")
        if problems:
            raise ValueError(f"{tax_rates_file.name}: {'; '.join(problems)}.")

        return {state: float(rate) for state, rate in rates.items()}
    except (OSError, ValueError) as exc:
        raise RuntimeError(f"Could not load {tax_rates_file.name}: {exc}") from exc
