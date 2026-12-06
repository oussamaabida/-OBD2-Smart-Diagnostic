import unittest
from unittest.mock import Mock

from obd_scanner import OBD2Scanner


class TestOBD2Scanner(unittest.TestCase):

    def setUp(self):
        self.scanner = OBD2Scanner()

    def test_initial_connection_is_none(self):
        self.assertIsNone(self.scanner.connection)

    def test_read_sensor_without_connection(self):
        result = self.scanner.read_sensor(Mock())
        self.assertIsNone(result)

    def test_read_fault_codes_without_connection(self):
        result = self.scanner.read_fault_codes()
        self.assertEqual(result, [])

    def test_disconnect_without_connection(self):
        self.scanner.disconnect()
        self.assertIsNone(self.scanner.connection)

    def test_disconnect_closes_connection(self):
        connection = Mock()
        self.scanner.connection = connection

        self.scanner.disconnect()

        connection.close.assert_called_once()
        self.assertIsNone(self.scanner.connection)


if __name__ == "__main__":
    unittest.main()
