# tests.py
import unittest
from main import calculate_balance, calculate_income, calculate_expense

class TestFinancialTracker(unittest.TestCase):

    def setUp(self):
        """Подготовка тестовых данных"""
        self.transactions = [
            {"amount": 45000.00},
            {"amount": -1200.00},
            {"amount": -3500.00},
            {"amount": 8000.00},
            {"amount": -890.00},
            {"amount": 12000.00}
        ]

    def test_calculate_balance(self):
        self.assertAlmostEqual(calculate_balance(self.transactions), 59410.00, places=2)

    def test_calculate_income(self):
        self.assertAlmostEqual(calculate_income(self.transactions), 65000.00, places=2)

    def test_calculate_expense(self):
        self.assertAlmostEqual(calculate_expense(self.transactions), 5590.00, places=2)

    def test_empty_transactions(self):
        self.assertEqual(calculate_balance([]), 0)
        self.assertEqual(calculate_income([]), 0)
        self.assertEqual(calculate_expense([]), 0)

    def test_only_income(self):
        data = [{"amount": 5000}, {"amount": 15000}]
        self.assertEqual(calculate_balance(data), 20000)
        self.assertEqual(calculate_income(data), 20000)
        self.assertEqual(calculate_expense(data), 0)

    def test_only_expense(self):
        data = [{"amount": -3000}, {"amount": -7000}]
        self.assertEqual(calculate_balance(data), -10000)
        self.assertEqual(calculate_income(data), 0)
        self.assertEqual(calculate_expense(data), 10000)

    def test_negative_balance(self):
        data = [{"amount": -15000}, {"amount": -5000}]
        self.assertEqual(calculate_balance(data), -20000)

    def test_large_numbers(self):
        data = [{"amount": 1000000.50}, {"amount": -250000.75}]
        self.assertAlmostEqual(calculate_balance(data), 749999.75, places=2)

    def test_floats_precision(self):
        data = [{"amount": 1234.567}, {"amount": -789.123}]
        self.assertAlmostEqual(calculate_balance(data), 445.444, places=3)


if __name__ == "__main__":
    unittest.main(verbosity=2)