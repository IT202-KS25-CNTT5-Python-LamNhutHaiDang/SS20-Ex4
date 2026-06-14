import unittest
from main import calculate_actual_pay


class TestPayroll(unittest.TestCase):

    # Active = 100%
    def test_active_player_full_salary(self):
        player = {
            "salary": 5000,
            "status": "Active"
        }
        self.assertEqual(calculate_actual_pay(player), 5000)

    # Benched = 50%
    def test_benched_player_half_salary(self):
        player = {
            "salary": 6000,
            "status": "Benched"
        }
        self.assertEqual(calculate_actual_pay(player), 3000)


if __name__ == "__main__":
    unittest.main()