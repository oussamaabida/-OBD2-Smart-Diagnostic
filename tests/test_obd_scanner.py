
import unittest
from unittest.mock import Mock, patch

from obd_scanner import OBD2Scanner


class TestOBD2Scanner(unittest.TestCase):

    def setUp(self):
        self.scanner = OBD2Scanner()

    def test_initial_connection_is_none(self):
        self.assertIsNone(self.scanner.connection)

    def test_read_sensor_without_connection(self):
        self.assertIsNone(self.scanner.read_sensor(Mock()))

    def test_read_fault_codes_without_connection(self):
        self.assertEqual(self.scanner.read_fault_codes(), [])

    def test_disconnect_without_connection(self):
        self.scanner.disconnect()
        self.assertIsNone(self.scanner.connection)

    def test_disconnect_closes_connection(self):
        connection = Mock()
        self.scanner.connection = connection

        self.scanner.disconnect()

        connection.close.assert_called_once()
        self.assertIsNone(self.scanner.connection)

    @patch("obd_scanner.obd.OBD")
    def test_successful_connection(self, mock_obd):
        connection = Mock()
        connection.is_connected.return_value = True
        mock_obd.return_value = connection

        self.assertTrue(self.scanner.connect())
        self.assertIs(self.scanner.connection, connection)

    @patch("obd_scanner.obd.OBD")
    def test_failed_connection(self, mock_obd):
        connection = Mock()
        connection.is_connected.return_value = False
        mock_obd.return_value = connection

        self.assertFalse(self.scanner.connect())

    @patch("obd_scanner.obd.OBD")
    def test_connection_exception(self, mock_obd):
        mock_obd.side_effect = Exception("Connection error")

        self.assertFalse(self.scanner.connect())

    def test_read_sensor_success(self):
        connection = Mock()
        response = Mock()
        response.is_null.return_value = False
        response.value = 85

        connection.is_connected.return_value = True
        connection.query.return_value = response
        self.scanner.connection = connection

        self.assertEqual(self.scanner.read_sensor(Mock()), 85)

    def test_read_fault_codes_success(self):
        connection = Mock()
        response = Mock()
        response.is_null.return_value = False
        response.value = [("P0300", "Misfire detected")]

        connection.is_connected.return_value = True
        connection.query.return_value = response
        self.scanner.connection = connection

        self.assertEqual(
            self.scanner.read_fault_codes(),
            response.value
        )

    def test_sensor_null_response(self):
        connection = Mock()
        response = Mock()
        response.is_null.return_value = True

        connection.is_connected.return_value = True
        connection.query.return_value = response
        self.scanner.connection = connection

        self.assertIsNone(self.scanner.read_sensor(Mock()))

    def test_sensor_reading_exception(self):
        connection = Mock()
        connection.is_connected.return_value = True
        connection.query.side_effect = Exception("Sensor error")
        self.scanner.connection = connection

        self.assertIsNone(self.scanner.read_sensor(Mock()))

    def test_fault_code_reading_exception(self):
        connection = Mock()
        connection.is_connected.return_value = True
        connection.query.side_effect = Exception("DTC error")
        self.scanner.connection = connection

        self.assertEqual(self.scanner.read_fault_codes(), [])


if __name__ == "__main__":
    unittest.main()
