"""
OBD2 Smart Diagnostic
Main Application
Version: 0.1.0
"""

from dtc_database import DTC_DATABASE, get_fault
from simulator import simulate_live_data, simulate_fault_codes


def show_menu():
    print("\n==============================")
    print("      OBD2 SMART DIAGNOSTIC")
    print("==============================")
    print("1. Simulate live vehicle data")
    print("2. Simulate diagnostic trouble codes")
    print("3. Browse DTC database")
    print("4. Exit")
    print("==============================")


def show_live_data():
    data = simulate_live_data()

    print("\n====== SIMULATED LIVE DATA ======")

    for name, value in data.items():
        print(f"{name}: {value}")

    print("================================")


def show_fault_codes():
    codes = simulate_fault_codes()

    print("\n====== DIAGNOSTIC RESULTS ======")

    if not codes:
        print("No simulated faults detected.")
        return

    for code in codes:
        fault = get_fault(code)

        if fault:
            print(f"\nCode: {code}")
            print(f"System: {fault['system']}")
            print(f"Name: {fault['name']}")
            print(f"Description: {fault['description']}")
            print("Possible causes:")

            for cause in fault["possible_causes"]:
                print(f"- {cause}")


def browse_dtc_database():
    print("\n====== DTC DATABASE ======")

    for code, fault in DTC_DATABASE.items():
        print(f"{code} - {fault['name']}")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            show_live_data()

        elif choice == "2":
            show_fault_codes()

        elif choice == "3":
            browse_dtc_database()

        elif choice == "4":
            print("Thank you for using OBD2 Smart Diagnostic.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

