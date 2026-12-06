
import unittest

from live_data import LIVE_COMMANDS, read_live_data


class FakeScanner:
    def read_sensor(self, command):
        return "mock-value"


class UnavailableScanner:
    def read_sensor(self, command):
        return None


class TestLiveData(unittest.TestCase):

    def test_live_commands_exist(self):
        self.assertGreater(len(LIVE_COMMANDS), 0)

    def test_read_live_data(self):
        scanner = FakeScanner()
        data = read_live_data(scanner)

        self.assertEqual(
            set(data.keys()),
            set(LIVE_COMMANDS.keys())
        )

        for value in data.values():
            self.assertEqual(value, "mock-value")

    def test_unavailable_sensor_data(self):
        scanner = UnavailableScanner()
        data = read_live_data(scanner)

        self.assertEqual(
            set(data.keys()),
            set(LIVE_COMMANDS.keys())
        )

        for value in data.values():
            self.assertIsNone(value)

    def test_partial_sensor_availability(self):
        class PartialScanner:
            def read_sensor(self, command):
                if command == LIVE_COMMANDS["Engine RPM"]:
                    return 1500
                return None

        data = read_live_data(PartialScanner())

        self.assertEqual(data["Engine RPM"], 1500)

        for name, value in data.items():
            if name != "Engine RPM":
                self.assertIsNone(value)


if __name__ == "__main__":
    unittest.main()
