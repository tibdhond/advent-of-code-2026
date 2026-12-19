from typing import override

from day10 import pre_process, part1, part2
import unittest


class Tests(unittest.TestCase):
    processed: list[str] = []

    @override
    def setUp(self):
        self.processed = pre_process([
            "###################",
            "#@#...#@....#@....#",
            "#.#.#.#.###.#.#####",
            "#...#.#.#.#.#.#...#",
            "#.#####.#.#.#.#.#.#",
            "#....S#...#S#...#S#",
            "###################",
            "",
            "#########################",
            "#@..#.#@....#@..#.#@....#",
            "#.###.#.#####.#.#.#####.#",
            "#.....#.#...#.#.#.#.#...#",
            "#####.#.#.###.###.#.#.###",
            "#....S#....S#....S#....S#",
            "#########################",
            "",
            "#########################",
            "#@..#...#@....#.#@......#",
            "#.#.#.#.#.#####.#.#.#####",
            "#.#...#.#.#.....#.#.....#",
            "#.#######.#.###.#.#####.#",
            "#...#...#.#...#.#.#...#.#",
            "#.#.#.###.###.#.#.###.#.#",
            "#.#....S#.....#S#...#..S#",
            "#########################"
        ])

    def test_part1(self):
        expected = 48384
        solution: int = part1(self.processed)
        self.assertEqual(solution, expected)

    # def test_part2(self):
    #         expected = ""
            
    #         solution = part2(self.processed)
    #         self.assertEqual(solution, expected)

if __name__ == '__main__':
    unittest.main()

