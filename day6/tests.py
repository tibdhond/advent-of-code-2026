from day6 import pre_process, part1, find_coordinate
import unittest


class Tests(unittest.TestCase):

    def test_part1(self):
        expected = 6

        # input = pre_process([
        #     "7-8",
        #     "6-9,8",
        #     "1-4,6",
        #     "5-7,6,2",
        #     "9-2,4",
        #     "3-1",
        #     "8-3",
        # ])
        # solution = part1(input)
        # self.assertEqual(solution, expected)

    def test_part2(self):
            expected = (12,22)

            input = pre_process([
                "7-8",
                "6-9,8",
                "1-4,6",
                "5-7,6,2",
                "9-2,4",
                "3-1",
                "8-3",
            ])
            solution = find_coordinate(input, 7, [(11,20), (10,22), (12,20)])
            self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

