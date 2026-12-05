"""Unit test suite for calc_ops."""

import unittest

from calc_ops import add, divide, multiply, subtract


class TestAddOperation(unittest.TestCase):
    def test_positive_integers(self) -> None:
        self.assertEqual(add(12, 8), 20)

    def test_negative_values(self) -> None:
        self.assertEqual(add(-7, 3), -4)

    def test_floating_point(self) -> None:
        self.assertAlmostEqual(add(2.5, 1.25), 3.75)

    def test_zero_identity(self) -> None:
        self.assertEqual(add(42, 0), 42)


class TestSubtractOperation(unittest.TestCase):
    def test_positive_result(self) -> None:
        self.assertEqual(subtract(15, 6), 9)

    def test_negative_result(self) -> None:
        self.assertEqual(subtract(4, 11), -7)

    def test_floating_point(self) -> None:
        self.assertAlmostEqual(subtract(5.5, 2.2), 3.3)

    def test_zero_difference(self) -> None:
        self.assertEqual(subtract(9, 9), 0)


class TestMultiplyOperation(unittest.TestCase):
    def test_positive_integers(self) -> None:
        self.assertEqual(multiply(4, 5), 20)

    def test_negative_factor(self) -> None:
        self.assertEqual(multiply(-3, 4), -12)

    def test_zero_factor(self) -> None:
        self.assertEqual(multiply(7, 0), 0)


class TestDivideOperation(unittest.TestCase):
    def test_exact_division(self) -> None:
        self.assertEqual(divide(18, 3), 6.0)

    def test_float_quotient(self) -> None:
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_zero_divisor_raises(self) -> None:
        with self.assertRaises(ValueError):
            divide(9, 0)


if __name__ == "__main__":
    unittest.main()
