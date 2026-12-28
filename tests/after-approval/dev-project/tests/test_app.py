import unittest

from app import cart, mobile_api, web


class AppTest(unittest.TestCase):
    def test_login(self):
        self.assertEqual(web.login({"name": "rina", "password": "tea-and-rain"})[0], 200)
        self.assertEqual(web.login({"name": "rina", "password": "x"})[0], 401)

    def test_token(self):
        self.assertEqual(mobile_api.create_token({"user": "rina", "pass": "tea-and-rain"})[0], 200)

    def test_total_counts_quantity(self):
        self.assertEqual(cart.total([{"price": 200, "qty": 3}]), 600)


if __name__ == "__main__":
    unittest.main()
