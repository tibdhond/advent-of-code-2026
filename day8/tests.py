from day8 import pre_process, part1, part2, triangular_fit, backwards_find
import unittest


class Tests(unittest.TestCase):

    def test_part1(self):
        expected = "dceacbed"

        input = pre_process([
            "Seed: abcde",
            "Password start: 60",
            "Password length: 8"
        ])

        solution = part1(input)
        self.assertEqual(solution, expected)

    def test_triangular_fit1(self):
        expected = 3
        self.assertEqual(triangular_fit(6), expected)

    def test_triangular_fit2(self):
        expected = 4
        self.assertEqual(triangular_fit(7), expected)

    def test_triangular_fit3(self):
        expected = 4
        self.assertEqual(triangular_fit(10), expected)

    def test_triangular_fit4(self):
        expected = 11
        self.assertEqual(triangular_fit(60), expected)

    def test_backwards_find(self):
        expected = "dceacbed"
        self.assertEqual(backwards_find("abcde", 60, 8), expected)

    def test_part2(self):
        expected = "edebcaac"

        input = pre_process([
            "Seed: abcde",
            "Password start: 60",
            "Password length: 8"
        ])

        solution = part2(input)
        self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

