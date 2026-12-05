from day1 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    def setUp(self):
        self.processed = pre_process("test_input.txt")

    def test_part1(self):
        solution = part1(self.processed)
        self.assertEqual(solution, 186276)

    def test_part2(self):
        solution = part2(self.processed)
        self.assertEqual(solution, 193050)

if __name__ == '__main__':
    unittest.main()
