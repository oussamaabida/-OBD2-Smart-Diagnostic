import unittest

from dtc_database import (
    DTC_DATABASE,
    get_fault,
    list_fault_codes,
    get_faults_by_system,
    add_fault,
)


class TestDTCDatabase(unittest.TestCase):

    def test_database_contains_faults(self):
        self.assertGreater(len(DTC_DATABASE), 0)

    def test_get_existing_fault(self):
        fault = get_fault("P0300")
        self.assertIsNotNone(fault)
        self.assertEqual(
            fault["name"],
            "Random/Multiple Cylinder Misfire"
        )

    def test_get_fault_case_insensitive(self):
        self.assertEqual(
            get_fault("p0300"),
            get_fault("P0300")
        )

    def test_get_unknown_fault(self):
        self.assertIsNone(get_fault("P9999"))

    def test_list_fault_codes(self):
        codes = list_fault_codes()
        self.assertEqual(codes, sorted(DTC_DATABASE.keys()))

    def test_get_fault_with_spaces(self):
        self.assertEqual(
            get_fault(" P0300 "),
            get_fault("P0300")
        )

    def test_get_fault_invalid_input(self):
        self.assertIsNone(get_fault(None))

    def test_get_faults_by_system(self):
        faults = get_faults_by_system("Ignition")
        self.assertIn("P0300", faults)

    def test_get_faults_by_system_case_insensitive(self):
        self.assertEqual(
            get_faults_by_system("ignition"),
            get_faults_by_system("Ignition")
        )

    def test_get_faults_by_unknown_system(self):
        self.assertEqual(get_faults_by_system("Unknown"), {})

    def test_add_new_fault(self):
        code = "P9998"

        try:
            result = add_fault(
                code,
                "Engine",
                "Test Fault",
                "Test description",
                ["Test cause"]
            )

            self.assertTrue(result)
            self.assertIsNotNone(get_fault(code))

        finally:
            DTC_DATABASE.pop(code, None)

    def test_add_duplicate_fault(self):
        with self.assertRaises(ValueError):
            add_fault(
                "P0300",
                "Engine",
                "Duplicate",
                "Duplicate test",
                ["Test cause"]
            )

    def test_add_invalid_fault_code(self):
        with self.assertRaises(ValueError):
            add_fault(
                None,
                "Engine",
                "Test",
                "Description",
                []
            )


if __name__ == "__main__":
    unittest.main()
