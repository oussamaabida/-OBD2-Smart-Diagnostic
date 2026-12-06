"""
OBD2 Smart Diagnostic
Live Vehicle Data Module
Version: 0.1.0
"""

import obd


LIVE_COMMANDS = {
    "Engine RPM": obd.commands.RPM,
    "Vehicle Speed": obd.commands.SPEED,
    "Coolant Temperature": obd.commands.COOLANT_TEMP,
    "Engine Load": obd.commands.ENGINE_LOAD,
    "Throttle Position": obd.commands.THROTTLE_POS,
    "Intake Air Temperature": obd.commands.INTAKE_TEMP,
}


def read_live_data(scanner):
    """Read supported live parameters from the vehicle."""

    results = {}

    for name, command in LIVE_COMMANDS.items():
        value = scanner.read_sensor(command)
        results[name] = value

    return results


def display_live_data(scanner):
    """Display available live vehicle parameters."""

    data = read_live_data(scanner)

    print("\n====== LIVE ENGINE DATA ======")

    for name, value in data.items():
        if value is not None:
            print(f"{name}: {value}")
        else:
            print(f"{name}: Not available")

    print("==============================")

