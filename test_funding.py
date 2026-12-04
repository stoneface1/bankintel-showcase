import unittest
from decimal import Decimal

from funding import dollars, loan_deposit_pct


class FundingTests(unittest.TestCase):
    def test_units(self):
        self.assertEqual(dollars(800_000), Decimal("800000000"))
        self.assertIsNone(dollars(None))

    def test_quarterly_change(self):
        first = loan_deposit_pct(dollars(800_000), dollars(1_000_000))
        second = loan_deposit_pct(dollars(840_000), dollars(1_100_000))
        self.assertEqual(first, 80)
        self.assertEqual(round(second - first, 2), Decimal("-3.64"))

    def test_unavailable_and_zero(self):
        for loans, deposits in [(None, 10), (10, None), (10, 0)]:
            self.assertIsNone(loan_deposit_pct(loans, deposits))
        self.assertEqual(loan_deposit_pct(dollars(0), dollars(10)), 0)
