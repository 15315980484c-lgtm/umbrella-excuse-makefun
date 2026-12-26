import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_length_within_limits(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 200)
        self.assertGreaterEqual(len(ENTRY), 130)
        self.assertLessEqual(len(ENTRY), 180)

    def test_single_sentence(self):
        self.assertTrue(ENTRY.endswith("."))
        self.assertEqual(ENTRY.count("."), 1)
        self.assertNotIn("\n", ENTRY)

    def test_first_person_umbrella_voice(self):
        self.assertTrue(ENTRY.startswith("I "))
        self.assertIn("drizzles", ENTRY)
        self.assertIn("puddle", ENTRY)


if __name__ == "__main__":
    unittest.main()
