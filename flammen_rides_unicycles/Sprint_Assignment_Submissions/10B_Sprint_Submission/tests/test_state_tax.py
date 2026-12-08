import json
import tempfile
import unittest
from pathlib import Path

from checkout import _calculate_financials
from dictionaries import load_state_tax_rates
from pos_defaults import US_STATE_CODES


class StateTaxTests(unittest.TestCase):
    def test_rates_cover_supported_states_and_include_zero_rates(self) -> None:
        rates = load_state_tax_rates()

        self.assertEqual(set(rates), set(US_STATE_CODES))
        self.assertEqual(rates["IL"], 0.0625)
        self.assertEqual(rates["OR"], 0.0)

    def test_calculates_tax_from_shipping_state_not_billing_state(self) -> None:
        financials = _calculate_financials(
            {
                "billing": {"state": "IL"},
                "shipping": {
                    "destination": {"state": "CA"},
                    "shipping_cost": 25.0,
                },
            }
        )

        self.assertAlmostEqual(financials["tax_amount"], 450.0 * 0.0725)
        self.assertAlmostEqual(
            financials["total_cost"], 450.0 + 25.0 + 450.0 * 0.0725
        )

    def test_zero_rate_state_has_no_tax(self) -> None:
        financials = _calculate_financials(
            {"shipping": {"destination": {"state": "OR"}, "shipping_cost": 25.0}}
        )

        self.assertEqual(financials["tax_amount"], 0.0)
        self.assertEqual(financials["total_cost"], 475.0)

    def test_rejects_incomplete_or_invalid_rate_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            rates_file = Path(directory) / "rates.json"

            rates_file.write_text(json.dumps({"IL": 0.0625}), encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "missing rates"):
                load_state_tax_rates(rates_file)

            rates = {state: 0.05 for state in US_STATE_CODES}
            rates["IL"] = True
            rates_file.write_text(json.dumps(rates), encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "invalid rates"):
                load_state_tax_rates(rates_file)

    def test_requires_a_valid_shipping_state(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "destination state"):
            _calculate_financials(
                {"shipping": {"destination": {}, "shipping_cost": 25.0}}
            )

        with self.assertRaisesRegex(
            RuntimeError, "Invalid shipping destination state"
        ):
            _calculate_financials(
                {"shipping": {"destination": {"state": "XX"}, "shipping_cost": 25.0}}
            )


if __name__ == "__main__":
    unittest.main()
