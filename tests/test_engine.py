import unittest
from engine.inference_engine import diagnose

class TestAndroidForwardChaining(unittest.TestCase):
    def test_battery_diagnosis(self):
        result = diagnose(["A01", "A02"])
        self.assertEqual(result["diagnoses"][0]["code"], "D01")
        self.assertIn("R01", result["diagnoses"][0]["rules"])

    def test_screen_diagnosis(self):
        result = diagnose(["A05", "A07"])
        self.assertEqual(result["diagnoses"][0]["code"], "D02")

    def test_single_symptom_has_no_rule(self):
        result = diagnose(["A01"])
        self.assertEqual(result["diagnoses"], [])

    def test_camera_diagnosis(self):
        result = diagnose(["A19", "A20"])
        self.assertEqual(result["diagnoses"][0]["code"], "D07")

if __name__ == "__main__":
    unittest.main()
