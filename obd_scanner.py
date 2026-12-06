
"""
OBD2 Smart Diagnostic
OBD-II Scanner Module
Version: 0.2.0
"""

import obd


class OBD2Scanner:

    def __init__(self, port=None):
        self.connection = None
        self.port = port

    def connect(self):
        """Connect to an OBD-II adapter."""

        connection = None

        try:
            if self.connection:
                self.disconnect()

            connection = obd.OBD(
                portstr=self.port,
                fast=False
            )

            if connection.is_connected():
                self.connection = connection
                print("Successfully connected to vehicle ECU.")
                return True

            print("Connection failed: Adapter not detected.")

            try:
                connection.close()
            except Exception:
                pass

            self.connection = None
            return False

        except Exception as error:
            if connection:
                try:
                    connection.close()
                except Exception:
                    pass

            self.connection = None
            print(f"OBD connection error: {error}")
            return False

    def disconnect(self):
        """Close the OBD-II connection safely."""

        if self.connection:
            connection = self.connection
            self.connection = None

            try:
                connection.close()
                print("Disconnected from vehicle.")
            except Exception as error:
                print(f"Disconnect error: {error}")

    def read_fault_codes(self):
        """Read diagnostic trouble codes."""

        if not self.connection or not self.connection.is_connected():
            print("Please connect to a vehicle first.")
            return []

        try:
            response = self.connection.query(
                obd.commands.GET_DTC
            )

            if response.is_null():
                return []

            return response.value

        except Exception as error:
            print(f"Error reading fault codes: {error}")
            return []

    def read_sensor(self, command):
        """Read a supported live sensor command."""

        if not self.connection or not self.connection.is_connected():
            return None

        try:
            supported_commands = self.connection.supported_commands

            if supported_commands is not None:
                try:
                    if command not in supported_commands:
                        print("Sensor command is not supported by this vehicle.")
                        return None
                except TypeError:
                    pass

            response = self.connection.query(command)

            if response.is_null():
                return None

            return response.value

        except Exception as error:
            print(f"Sensor reading error: {error}")
            return None
