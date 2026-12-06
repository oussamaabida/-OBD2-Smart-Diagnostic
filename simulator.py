"""
OBD2 Smart Diagnostic
Vehicle Data Simulator
Version: 0.1.0
"""

import random
from datetime import datetime


def simulate_live_data():
    """
    Generate simulated engine sensor readings.
    These values are for software testing only.
    """

    return {
        "engine_rpm": random.randint(750, 3500),
        "vehicle_speed": random.randint(0, 120),
        "coolant_temperature": random.randint(75, 105),
        "engine_load": random.randint(10, 85),
        "throttle_position": random.randint(5, 70),
        "intake_air_temperature": random.randint(20, 45),
        "timestamp": datetime.now().isoformat()
    }


def simulate_fault_codes():
    """
    Generate simulated diagnostic trouble codes.
    """

    available_codes = [
        "P0300",
        "P0171",
        "P0420",
        "P0115"
    ]

    return random.sample(
        available_codes,
        k=random.randint(0, 2)
    )


def display_live_data():
    """Display simulated vehicle sensor data."""

    data = simulate_live_data()

    print("\n===== SIMULATED LIVE DATA =====")

    print(f"Engine RPM: {data['engine_rpm']} RPM")
    print(f"Vehicle Speed: {data['vehicle_speed']} km/h")
    print(f"Coolant Temperature: {data['coolant_temperature']} °C")
    print(f"Engine Load: {data['engine_load']} %")
    print(f"Throttle Position: {data['throttle_position']} %")
    print(
        f"Intake Air Temperature: "
        f"{data['intake_air_temperature']} °C"
    )

    print(f"Timestamp: {data['timestamp']}")


if __name__ == "__main__":
    display_live_data()

