from day5 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    def test_part1(self):
        expected = 4268

        input = pre_process(["[9] [*9] [/2] [1->9] [oct] [bksp]"])
        solution = part1(input)
        self.assertEqual(solution, expected)

    def test_part2(self):
            expected = 35332647
            
            input = pre_process(["[9] [*9] [/2] [1->9] [oct] [bksp]"])
            solution = part2(input)
            self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

