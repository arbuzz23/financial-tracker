# testsApi.py
import requests
import unittest

BASE_URL = "http://localhost:8000"

class TestFinancialAPI(unittest.TestCase):

    def test_get_home_page(self):
        """Тест 1: Главная страница возвращает HTML"""
        response = requests.get(BASE_URL + "/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers.get("Content-Type", ""))
        print("✓ GET / — главная страница работает")

    def test_post_add_income(self):
        """Тест 2: Добавление дохода через API"""
        data = {"amount": 10000, "type": "income", "description": "Тест API доход"}
        response = requests.post(BASE_URL + "/add", data=data)
        self.assertEqual(response.status_code, 200)
        print("✓ POST /add (income) — работает")

    def test_post_add_expense(self):
        """Тест 3: Добавление расхода через API"""
        data = {"amount": 2500, "type": "expense", "description": "Тест API расход"}
        response = requests.post(BASE_URL + "/add", data=data)
        self.assertEqual(response.status_code, 200)
        print("✓ POST /add (expense) — работает")

    def test_post_clear(self):
        """Тест 4: Очистка всех операций"""
        response = requests.post(BASE_URL + "/clear")
        self.assertEqual(response.status_code, 200)
        print("✓ POST /clear — работает")


if __name__ == "__main__":
    unittest.main(verbosity=2)