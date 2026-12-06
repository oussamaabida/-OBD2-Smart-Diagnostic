import unittest

from live_data import LIVE_COMMANDS, read_live_data


class FakeScanner:
    def read_sensor(self, command):
        return "mock-value"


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


if __name__ == "__main__":
    unittest.main()
