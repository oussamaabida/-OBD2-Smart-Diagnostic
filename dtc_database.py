
"""
OBD2 Smart Diagnostic
Diagnostic Trouble Code Database
"""

DTC_DATABASE = {
    "P0300": {
        "system": "Ignition",
        "name": "Random/Multiple Cylinder Misfire",
        "description": "Random or multiple cylinder misfires detected.",
        "type": "Generic",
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
        "type": "Generic",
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
        "type": "Generic",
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
        "type": "Generic",
        "possible_causes": [
            "Faulty coolant temperature sensor",
            "Damaged wiring",
            "Poor electrical connection"
        ]
    }
}


def get_fault(code):
    """Return diagnostic information for a DTC code."""
    if not isinstance(code, str):
        return None

    return DTC_DATABASE.get(code.strip().upper())


def list_fault_codes():
    """Return all available diagnostic trouble codes."""
    return sorted(DTC_DATABASE.keys())


def get_faults_by_system(system):
    """Return all faults belonging to a specific system."""
    if not isinstance(system, str):
        return {}

    return {
        code: fault
        for code, fault in DTC_DATABASE.items()
        if fault["system"].lower() == system.strip().lower()
    }


def add_fault(code, system, name, description, possible_causes, fault_type="Generic"):
    """Add a new diagnostic trouble code."""
    if not isinstance(code, str):
        raise ValueError("DTC code must be a string.")

    code = code.strip().upper()

    if not code:
        raise ValueError("DTC code cannot be empty.")

    if code in DTC_DATABASE:
        raise ValueError(f"DTC code {code} already exists.")

    if not all(isinstance(value, str) and value.strip()
               for value in [system, name, description, fault_type]):
        raise ValueError("System, name, description and type are required.")

    if not isinstance(possible_causes, list):
        raise ValueError("Possible causes must be a list.")

    DTC_DATABASE[code] = {
        "system": system.strip(),
        "name": name.strip(),
        "description": description.strip(),
        "type": fault_type.strip(),
        "possible_causes": possible_causes
    }

    return True
