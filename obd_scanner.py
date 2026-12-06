"""
OBD2 Smart Diagnostic
OBD-II Scanner Module
Version: 0.1.0
"""

import obd


class OBD2Scanner:

    def __init__(self, port=None):
        self.connection = None
        self.port = port

    def connect(self):
        """Connect to an OBD-II adapter."""

        try:
            self.connection = obd.OBD(
                portstr=self.port,
                fast=False
            )

            if self.connection.is_connected():
                print("Successfully connected to vehicle ECU.")
                return True

            print("Connection failed: Adapter not detected.")
            return False

        except Exception as error:
            print(f"OBD connection error: {error}")
            return False

    def disconnect(self):
        """Close the OBD-II connection."""

        if self.connection:
            self.connection.close()
            self.connection = None
            print("Disconnected from vehicle.")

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
            response = self.connection.query(command)

            if response.is_null():
                return None

            return response.value

        except Exception as error:
            print(f"Sensor reading error: {error}")
            return None

