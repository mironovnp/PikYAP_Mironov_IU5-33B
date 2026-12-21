import unittest
from main import houses, streets, houses_streets, query_b1, query_b2, query_b3

class TestQueries(unittest.TestCase):
    def test_b1(self):
        expected = [
            ("Александровский", "Арбат"),
            ("Аврора", "Тверская"),
            ("Атлант", "Садовая"),
        ]
        self.assertEqual(query_b1(houses, streets), expected)

    def test_b2(self):
        expected = [("Тверская", 3), ("Арбат", 5), ("Садовая", 12)]
        self.assertEqual(query_b2(houses, streets), expected)

    def test_b3(self):
        expected = [
            ("Аврора", "Арбат"),
            ("Аврора", "Тверская"),
            ("Александровский", "Арбат"),
            ("Александровский", "Садовая"),
            ("Атлант", "Тверская"),
            ("Атлант", "Садовая"),
            ("Бастион", "Арбат"),
            ("Гранд", "Тверская"),
        ]
        self.assertEqual(query_b3(houses, streets, houses_streets), expected)

if __name__ == "__main__":
    unittest.main()
