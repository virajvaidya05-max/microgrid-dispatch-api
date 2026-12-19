import unittest
from model import calculate

class ModelTests(unittest.TestCase):
    def test_dispatch(self):
        result = calculate({'battery_kwh': 5, 'slots': [{'demand_kwh': 4, 'price_per_kwh': 0.2}, {'demand_kwh': 3, 'price_per_kwh': 0.5}]})
        self.assertEqual(result['battery_dispatch_kwh'], [2, 3])

    def test_missing_input(self):
        with self.assertRaises(KeyError):
            calculate({})

if __name__ == '__main__':
    unittest.main()
