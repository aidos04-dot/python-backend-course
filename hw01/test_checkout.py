import unittest
from decimal import Decimal

from checkout import build_receipt, discount_rate, parse_item

SAMPLE = """Хлеб             2 x 250.00 =    500.00
Молоко           3 x 480.00 =   1440.00
----------------------------------------
Итого:                          1940.00
Скидка:                            0.00
К оплате:                       1940.00"""


class ParseItemTest(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_item("Хлеб 250 2"), ("Хлеб", Decimal("250"), Decimal("2")))

    def test_invalid_lines_rejected(self):
        for line in ("Хлеб 250", "Хлеб 250 2 3", "Хлеб abc 2", "Хлеб 250 x", "Хлеб 250 0", "Хлеб 250 -1", "Хлеб nan 2"):
            with self.subTest(line=line):
                with self.assertRaises(ValueError):
                    parse_item(line)


class DiscountTest(unittest.TestCase):
    def test_thresholds(self):
        cases = {"9999.99": "0", "10000": "0.05", "29999.99": "0.05", "30000": "0.10"}
        for total, rate in cases.items():
            with self.subTest(total=total):
                self.assertEqual(discount_rate(Decimal(total)), Decimal(rate))


class ReceiptTest(unittest.TestCase):
    def test_sample(self):
        items = [("Хлеб", Decimal("250"), Decimal("2")), ("Молоко", Decimal("480"), Decimal("3"))]
        self.assertEqual(build_receipt(items), SAMPLE)

    def test_discount_lines(self):
        receipt = build_receipt([("ТВ", Decimal("10000"), Decimal("1"))])
        self.assertIn("Скидка:                          500.00", receipt)
        self.assertIn("К оплате:                       9500.00", receipt)

    def test_no_float_rounding_error(self):
        receipt = build_receipt([("Х", Decimal("0.1"), Decimal("3"))])
        self.assertIn("Итого:                             0.30", receipt)


if __name__ == "__main__":
    unittest.main()
