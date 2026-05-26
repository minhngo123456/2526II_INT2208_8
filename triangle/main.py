import unittest
def classify_triangle(a, b, c):
    if a < 1 or a > 100 or b < 1 or b > 100 or c < 1 or c > 100:
        return "Invalid Input"

    if a + b <= c or a + c <= b or b + c <= a:
        return "Not a Triangle"

    if a == b and b == c:
        return "Equilateral"

    if a == b or b == c or a == c:
        return "Isosceles"

    return "Scalene"


class TestTriangleClassifier(unittest.TestCase):

    def test_invalid_input_bva(self):
        self.assertEqual(classify_triangle(0, 50, 50), "Invalid Input")  # TC_01
        self.assertEqual(classify_triangle(101, 50, 50), "Invalid Input")  # TC_02
        self.assertEqual(classify_triangle(50, 0, 50), "Invalid Input")  # TC_03
        self.assertEqual(classify_triangle(50, 50, 101), "Invalid Input")  # TC_04

    def test_not_a_triangle(self):
        self.assertEqual(classify_triangle(10, 20, 50), "Not a Triangle")  # TC_05
        self.assertEqual(classify_triangle(1, 2, 3), "Not a Triangle")  # TC_06

    def test_equilateral_triangle(self):
        self.assertEqual(classify_triangle(50, 50, 50), "Equilateral")  # TC_07
        self.assertEqual(classify_triangle(100, 100, 100), "Equilateral")  # TC_08

    def test_isosceles_triangle(self):
        self.assertEqual(classify_triangle(50, 50, 40), "Isosceles")  # TC_09
        self.assertEqual(classify_triangle(40, 50, 50), "Isosceles")  # TC_10
        self.assertEqual(classify_triangle(50, 40, 50), "Isosceles")  # TC_11

    def test_scalene_triangle(self):
        self.assertEqual(classify_triangle(3, 4, 5), "Scalene")  # TC_12
        self.assertEqual(classify_triangle(98, 99, 100), "Scalene")  # TC_13


if __name__ == '__main__':
    unittest.main()