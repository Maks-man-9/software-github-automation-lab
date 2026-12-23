"""Basic unit tests for app/main.py."""

import unittest

from app.main import calculate_pass_status, greet


class TestMainApp(unittest.TestCase):
    def test_greet_returns_expected_message(self):
        result = greet("Maks")
        self.assertEqual(
            result,
            "Hello, Maks! Welcome to MAKS GitHub Automation Lab.",
        )

    def test_greet_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            greet("   ")

    def test_calculate_pass_status_pass(self):
        self.assertEqual(calculate_pass_status(75), "PASS")

    def test_calculate_pass_status_fail(self):
        self.assertEqual(calculate_pass_status(40), "FAIL")

    def test_calculate_pass_status_invalid_score(self):
        with self.assertRaises(ValueError):
            calculate_pass_status(120)


if __name__ == "__main__":
    unittest.main()