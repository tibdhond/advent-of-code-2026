from day8 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    def setUp(self):
        self.processed = pre_process([
            "Seed: abcde",
            "Password start: 60",
            "Password length: 8"
        ])

    def test_part1(self):
        expected = "dceacbed"

        solution = part1(self.processed)
        self.assertEqual(solution, expected)

    # def test_part2(self):
    #     expected = "edebcaac"
        
    #     solution = part2(self.processed)
    #     self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

