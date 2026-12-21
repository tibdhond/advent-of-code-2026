from day11 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    def setUp(self):
        self.processed = pre_process([
            "acc = acc + 48 if acc < 460",
            "acc = 1538 - acc",
            "acc = 2109 - acc if acc > 1055",
            "acc = acc + 513",
            "acc = acc + -8 if acc > 1554",
            "acc = 3937 - acc",
            "acc = 4773 - acc if acc > 2385",
            "acc = acc + 1 if acc > 2380",
            "acc = 4765 - acc if acc < 2382",
            "acc = acc + -1 if acc < 2384",
            "acc = 4769 - acc if acc < 2385",
            "acc = acc + -359",
        ])

    # def test_part1(self):
    #     expected = 3545

    #     solution = part1(self.processed)
    #     self.assertEqual(solution, expected)

    def test_part2(self):
            expected = 40
            
            solution = part2(self.processed)
            self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

