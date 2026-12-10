
import unittest

from scripts.sales import get_total_sales


class TestSales(unittest.TestCase):

    def test_total_sales(self):
        self.assertEqual(get_total_sales(), 600)


if __name__ == "__main__":
    unittest.main()

