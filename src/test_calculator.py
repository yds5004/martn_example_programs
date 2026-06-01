#!/usr/bin/env python3
"""
계산기 프로그램 테스트
"""

import unittest
from calculator import add, subtract, multiply, divide, calculate


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(10.5, 2.3), 12.8)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)
        self.assertEqual(subtract(0, 5), -5)
        self.assertEqual(subtract(-3, -3), 0)
        self.assertEqual(subtract(7.5, 2.5), 5.0)

    def test_multiply(self):
        self.assertEqual(multiply(4, 3), 12)
        self.assertEqual(multiply(-2, 5), -10)
        self.assertEqual(multiply(0, 100), 0)
        self.assertEqual(multiply(2.5, 4), 10.0)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(9, 3), 3)
        self.assertEqual(divide(-10, 2), -5)
        self.assertEqual(divide(7.5, 2.5), 3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_calculate(self):
        self.assertEqual(calculate(10, '+', 5), 15)
        self.assertEqual(calculate(10, '-', 5), 5)
        self.assertEqual(calculate(10, '*', 5), 50)
        self.assertEqual(calculate(10, '/', 5), 2)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(10, '%', 5)


if __name__ == '__main__':
    unittest.main()
