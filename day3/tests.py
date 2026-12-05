from day3 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):

    # def test_part1_1(self):
    #     expected = 1

    #     input = pre_process("#...#\n"
    #                         ".....\n"
    #                         ".....\n"
    #                         ".....\n"
    #                         "#...#")
    #     solution = part1(input)
    #     self.assertEqual(solution, expected)

    # def test_part1_2(self):
    #         expected = 1
    #         input = pre_process(
    #             ".#..#\n" 
    #             ".....\n"
    #             ".....\n"
    #             ".#..#\n"
    #             ".....")
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_3(self):
    #         expected = 1
    #         input = pre_process(
    #               ".....\n"
    #               ".....\n"
    #               ".##..\n"
    #               ".##..\n"
    #               "....."
    #             )
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_4(self):
    #         expected = 1
    #         input = pre_process("#.###\n"
    #                             ".##.#\n"
    #                             "##.##\n"
    #                             ".#.#.\n"
    #                             ".##.#")
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_5(self):
    #         expected = 2
    #         input = pre_process("#..#\n"
    #                             ".##.\n"
    #                             ".##.\n"
    #                             "#..#")
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_6(self):
    #         expected = 2
    #         input = pre_process("#...#\n"
    #                             ".....\n"
    #                             "..#.#\n"
    #                             ".....\n"
    #                             "#.#.#")
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_7(self):
    #         expected = 2
    #         input = pre_process("#...#..\n"
    #                             ".......\n"
    #                             "..#...#\n"
    #                             ".......\n"
    #                             "#...#..\n"
    #                             ".......\n"
    #                             "..#...#"
    #                             )
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_8(self):
    #         expected = 2
    #         input = pre_process(".##..\n"
    #                             ".##.#\n"
    #                             ".....\n"
    #                             "#.##.\n"
    #                             "..##.")
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_9(self):
    #         expected = 5
    #         input = pre_process("#.#.#\n" 
    #                             ".....\n"
    #                             "#.#.#\n"
    #                             ".....\n"
    #                             "#.#.#")
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part1_10(self):
    #         expected = 30
    #         input = pre_process("#####\n"
    #                             "#####\n"
    #                             "#####\n"
    #                             "#####\n"
    #                             "#####")
    #         solution = part1(input)
    #         self.assertEqual(solution, expected)

    # def test_part2_1(self):
    #     expected = 1

    #     input = pre_process("#...#\n"
    #                         ".....\n"
    #                         ".....\n"
    #                         ".....\n"
    #                         "#...#")
    #     solution = part2(input)
    #     self.assertEqual(solution, expected)

    # def test_part2_2(self):
    #         expected = 1
    #         input = pre_process(
    #             ".#...\n" 
    #             "....#\n"
    #             ".....\n"
    #             "#....\n"
    #             "...#.")
    #         solution = part2(input)
    #         self.assertEqual(solution, expected)

    # def test_part2_3(self):
    #         expected = 1
    #         input = pre_process(
    #                 "..#..\n"
    #                 ".....\n"
    #                 "#...#\n"
    #                 ".....\n"
    #                 "..#.."
    #             )
    #         solution = part2(input)
    #         self.assertEqual(solution, expected)

    # def test_part2_4(self):
    #         expected = 1
    #         input = pre_process("....#..\n"
    #                             ".......\n"
    #                             "#......\n"
    #                             ".......\n"
    #                             "......#\n"
    #                             ".......\n"
    #                             "..#....")
    #         solution = part2(input)
    #         self.assertEqual(solution, expected)

    # def test_part2_5(self):
    #         expected = 6
    #         input = pre_process("#..#..#\n"
    #                             ".......\n"
    #                             ".......\n"
    #                             "#..#..#\n"
    #                             ".......\n"
    #                             ".......\n"
    #                             "#..#..#")
    #         solution = part2(input)
    #         self.assertEqual(solution, expected)

    # def test_part2_6(self):
    #         expected = 6
    #         input = pre_process("..#....\n"
    #                             "....#..\n"
    #                             ".#....#\n"
    #                             "...#...\n"
    #                             "#....#.\n"
    #                             "..#....\n"
    #                             "....#..")
    #         solution = part2(input)
    #         self.assertEqual(solution, expected)

    def test_part2_7(self):
            expected = 5
            input = pre_process("#.###\n"
                                ".##.#\n"
                                "##.##\n"
                                ".#.#.\n"
                                ".##.#"
                                )
            solution = part2(input)
            self.assertEqual(solution, expected)

    # def test_part2_8(self):
    #         expected = 196
    #         input = pre_process("#######\n"
    #                             "#######\n"
    #                             "#######\n"
    #                             "#######\n"
    #                             "#######\n"
    #                             "#######\n"
    #                             "#######")
    #         solution = part2(input)
    #         self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

