import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import customer_support_bot as m
class T(unittest.TestCase):
    def test_hit(self):
        desk = m.Desk()
        desk.add("a1", "Refunds take five business days.")
        self.assertEqual(desk.answer("How many days do refunds take?")["source"], "a1")
    def test_handoff(self):
        desk = m.Desk(); desk.add("a1", "Refunds take five business days.")
        self.assertIsNone(desk.answer("kubernetes cluster")["source"])
    def test_duplicate(self):
        desk = m.Desk(); desk.add("a1", "Refunds take five days.")
        with self.assertRaises(ValueError):
            desk.add("a1", "Other policy text.")
