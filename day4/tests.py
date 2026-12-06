from day4 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    # def test_part1_1(self):
    #     expected = 3

    #     input = pre_process(["rgbrgbrgbr"])
    #     solution = part1(input)
    #     self.assertEqual(solution, expected)

    # def test_part1_2(self):
    #         expected = 2
    
    #         input = pre_process(["?rv"])
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    def test_part1_3(self):
        expected = 5

        input = pre_process(["o??v???y"])
        solution = part1(input)
        self.assertEqual(solution, expected)

    # def test_part1_4(self):
    #     expected = 4

    #     input = pre_process(["o??v???y"])
    #     solution = part1(input)
    #     self.assertEqual(solution, expected)

    # def test_part1_5(self):
    #     expected = 1

    #     input = pre_process(["??b?????"])
    #     solution = part1(input)
    #     self.assertEqual(solution, expected)

    # def test_part1_6(self):
    #     expected = 1

    #     input = pre_process(["???"])
    #     solution = part1(input)
    #     self.assertEqual(solution, expected)

    # def test_part2(self):
    #         expected = ""
            
    #         solution = part2(self.processed)
    #         self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

