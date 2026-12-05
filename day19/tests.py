from day19 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    def setUp(self):
        self.processed = pre_process("test_input.txt")

    def test_part1(self):
        expected = ""

        solution = part1(self.processed)
        self.assertEqual(solution, expected)

    def test_part2(self):
            expected = ""
            
            solution = part2(self.processed)
            self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

