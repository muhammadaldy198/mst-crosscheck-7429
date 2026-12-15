import unittest
from main import solve


class SolveTest(unittest.TestCase):
    def test_one_vertex(self):
        self.assertEqual(solve(1, 0, [], [], [], 4), 0)

    def test_single_edge(self):
        self.assertEqual(solve(2, 1, [0], [1], [7], 10), 7)

    def test_loop_only(self):
        self.assertEqual(solve(2, 1, [0], [0], [7], 10), -1)

    def test_triangle(self):
        self.assertEqual(
            solve(3, 3, [0, 1, 0], [1, 2, 2], [5, 1, 9], 30), 6)

    def test_disconnected(self):
        self.assertEqual(solve(4, 2, [0, 2], [1, 3], [1, 1], 20), -1)

    def test_star(self):
        n = 6
        U = [0] * 5 + [1, 2]
        V = [1, 2, 3, 4, 5, 2, 3]
        W = [3, 4, 5, 6, 7, 99, 99]
        self.assertEqual(solve(n, 7, U, V, W, 200), 25)


if __name__ == '__main__':
    unittest.main()
