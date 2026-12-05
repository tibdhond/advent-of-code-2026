from day2 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    def test_part1_1(self):
        expected = 11

        processed = pre_process(["roygbv"])
        solution = part1(processed)
        self.assertEqual(solution, expected)

    def test_part1_2(self):
            expected = 30

            processed = pre_process(["vbgyor"])
            solution = part1(processed)
            self.assertEqual(solution, expected)

    def test_part1_3(self):
            expected = 35
    
            processed = pre_process(["vvvvvv"])
            solution = part1(processed)
            self.assertEqual(solution, expected)

    def test_part2_1(self):
            expected = 33

            processed = pre_process(["vrvbvg"])
            solution = part2(processed)
            self.assertEqual(solution, expected)

    def test_part2_2(self):
                expected = 55

                processed = pre_process(["groovyyoyo"])
                solution = part2(processed)
                self.assertEqual(solution, expected)

    def test_part2_3(self):
                expected = 103

                processed = pre_process(["roygbvroygbvroygbv"])
                solution = part2(processed)
                self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

