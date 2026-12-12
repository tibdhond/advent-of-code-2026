from day7 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    def test_part1(self):
        expected = (10185,13797)

        input = pre_process([
            "A is at 10606,13707",
            "B is +17,-161 from A",
            "C is -91,+60 from D",
            "E is at 10379,13888",
            "G is +0,-0 from H",
            "SHOVEL is between F and C",
            "F is at 9960,13817",
            "D is between E and B"
        ])
        solution = part1(input)
        self.assertEqual(solution, expected)

    # def test_part2(self):
    #         expected = ""
            
    #         solution = part2(self.processed)
    #         self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

