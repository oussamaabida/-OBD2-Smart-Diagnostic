"""
OBD2 Smart Diagnostic
Diagnostic Trouble Code Database
"""

DTC_DATABASE = {
    "P0300": {
        "system": "Ignition",
        "name": "Random/Multiple Cylinder Misfire",
        "description": "Random or multiple cylinder misfires detected.",
        "possible_causes": [
            "Worn spark plugs",
            "Faulty ignition coils",
            "Fuel delivery problems",
            "Low engine compression"
        ]
    },
    "P0171": {
        "system": "Fuel System",
        "name": "System Too Lean (Bank 1)",
        "description": "The air-fuel mixture is too lean.",
        "possible_causes": [
            "Vacuum leak",
            "Dirty or faulty MAF sensor",
            "Low fuel pressure",
            "Intake air leak"
        ]
    },
    "P0420": {
        "system": "Exhaust",
        "name": "Catalyst System Efficiency Below Threshold",
        "description": "Catalyst efficiency is below the required threshold.",
        "possible_causes": [
            "Catalytic converter problem",
            "Faulty oxygen sensor",
            "Exhaust leak"
        ]
    },
    "P0115": {
        "system": "Engine Temperature",
        "name": "Engine Coolant Temperature Sensor Circuit",
        "description": "Fault detected in the coolant temperature sensor circuit.",
        "possible_causes": [
            "Faulty coolant temperature sensor",
            "Damaged wiring",
            "Poor electrical connection"
        ]
    }
}


def get_fault(code):
    """Return diagnostic information for a DTC code."""
    return DTC_DATABASE.get(code.upper())


def list_fault_codes():
    """Return all available diagnostic trouble codes."""
    return sorted(DTC_DATABASE.keys())

