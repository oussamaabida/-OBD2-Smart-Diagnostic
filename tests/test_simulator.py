
import unittest

from simulator import (
    simulate_live_data,
    simulate_fault_codes,
)


class TestSimulator(unittest.TestCase):

    def test_live_data_contains_required_values(self):
        data = simulate_live_data()

        expected_keys = {
            "engine_rpm",
            "vehicle_speed",
            "coolant_temperature",
            "engine_load",
            "throttle_position",
            "intake_air_temperature",
            "timestamp",
        }

        self.assertTrue(expected_keys.issubset(data.keys()))

    def test_live_data_values_are_numeric(self):
        data = simulate_live_data()

        numeric_keys = {
            "engine_rpm",
            "vehicle_speed",
            "coolant_temperature",
            "engine_load",
            "throttle_position",
            "intake_air_temperature",
        }

        for key in numeric_keys:
            self.assertIsInstance(data[key], (int, float))

    def test_engine_rpm_range(self):
        data = simulate_live_data()
        self.assertGreaterEqual(data["engine_rpm"], 750)
        self.assertLessEqual(data["engine_rpm"], 3500)

    def test_vehicle_speed_range(self):
        data = simulate_live_data()
        self.assertGreaterEqual(data["vehicle_speed"], 0)
        self.assertLessEqual(data["vehicle_speed"], 120)

    def test_fault_codes_are_valid(self):
        codes = simulate_fault_codes()

        valid_codes = {
            "P0300", "P0171", "P0420", "P0115"
        }

        self.assertLessEqual(len(codes), 2)
        self.assertEqual(len(codes), len(set(codes)))

        for code in codes:
            self.assertIn(code, valid_codes)


if __name__ == "__main__":
    unittest.main()
