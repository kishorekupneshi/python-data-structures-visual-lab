import unittest

from ds_lab.algorithms import (
    bfs_with_trace,
    dfs_with_trace,
    max_subarray_within_budget,
    top_k_elements_with_trace,
)
from ds_lab.cli import main


class TestAlgorithmsLab(unittest.TestCase):
    def setUp(self) -> None:
        self.graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["E"],
            "D": [],
            "E": [],
        }

    def test_bfs_vs_dfs_traversal_order(self) -> None:
        bfs_order, bfs_trace = bfs_with_trace(self.graph, "A")
        dfs_order, dfs_trace = dfs_with_trace(self.graph, "A")

        self.assertEqual(bfs_order, ["A", "B", "C", "D", "E"])
        self.assertEqual(dfs_order, ["A", "B", "D", "C", "E"])
        self.assertEqual(len(bfs_trace), 5)
        self.assertEqual(len(dfs_trace), 5)

    def test_top_k_min_heap(self) -> None:
        top3, trace = top_k_elements_with_trace([12, 4, 99, 23, 7, 55], 3)
        self.assertEqual(top3, [99, 55, 23])
        self.assertEqual(len(trace), 6)

    def test_sliding_window_budget(self) -> None:
        best_len, trace = max_subarray_within_budget([2, 1, 5, 1, 3, 2], 7)
        self.assertEqual(best_len, 3)
        self.assertEqual(len(trace), 6)

    def test_cli_commands_and_error_handling(self) -> None:
        self.assertEqual(main(["bfs", "--start", "A"]), 0)
        self.assertEqual(main(["topk", "--nums", "10", "3", "25", "--k", "2"]), 0)
        self.assertEqual(main(["window", "--nums", "1", "2", "3", "--budget", "4"]), 0)
        self.assertEqual(main(["bfs", "--start", "UNKNOWN"]), 1)


if __name__ == "__main__":
    unittest.main()
