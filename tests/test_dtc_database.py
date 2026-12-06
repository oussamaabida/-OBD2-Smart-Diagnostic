import unittest

from dtc_database import (
    DTC_DATABASE,
    get_fault,
    list_fault_codes,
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


if __name__ == "__main__":
    unittest.main()
