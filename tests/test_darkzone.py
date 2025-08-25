# tests/test_darkzone.py
import unittest
from src.darkzone.dark_mode import DarkZone

class TestDarkZone(unittest.TestCase):
    def setUp(self):
        self.dz = DarkZone()

    def test_access_denied_without_consent(self):
        result = self.dz.generate_unfiltered_dilemma()
        self.assertIn("error", result)

    def test_access_granted_with_consent(self):
        self.dz.enable("я принимаю ответственность")
        # Даже если не генерирует — доступ должен быть
        self.assertTrue(self.dz.access_granted)