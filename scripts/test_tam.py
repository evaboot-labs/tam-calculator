"""python3 -m unittest discover scripts"""
import unittest

import tam


def som(**counts):
    market = {"name": "Test", "bands": [{"id": "D", "label": "51-200", "acv": 1000}],
              "counts": {"tam": {"D": 500}, "sam": {"D": 200}, **counts}}
    totals = tam.calc(market)[1]
    return totals["som_accounts"], totals["som"]


class SomAccounts(unittest.TestCase):
    def test_zero_is_a_count(self):
        for zero in (0, "0"):
            with self.subTest(zero=zero):
                self.assertEqual(som(som_accounts=zero), (0, 0))

    def test_a_missing_count_falls_back_to_the_sam(self):
        for counts in ({}, {"som_accounts": None}, {"som_accounts": ""}):
            with self.subTest(counts=counts):
                self.assertEqual(som(**counts), (200, 10000))

    def test_a_normal_count_is_used(self):
        self.assertEqual(som(som_accounts="50"), (50, 2500))


if __name__ == "__main__":
    unittest.main()
