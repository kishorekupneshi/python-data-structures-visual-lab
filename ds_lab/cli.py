import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from ds_lab.algorithms import (
    bfs_with_trace,
    dfs_with_trace,
    max_subarray_within_budget,
    top_k_elements_with_trace,
)

DEFAULT_GRAPH = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": [],
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ds-lab",
        description="Step-by-step trace runner for BFS, DFS, min-heap top-K, and sliding window.",
    )
    sub = parser.add_subparsers(dest="algo", required=True)

    bfs_cmd = sub.add_parser("bfs", help="Run Breadth-First Search with trace")
    bfs_cmd.add_argument("--start", default="A", help="Start node (default: A)")
    bfs_cmd.add_argument("--graph-json", type=Path, default=None, help="Optional JSON adjacency list file")

    dfs_cmd = sub.add_parser("dfs", help="Run Depth-First Search with trace")
    dfs_cmd.add_argument("--start", default="A", help="Start node (default: A)")
    dfs_cmd.add_argument("--graph-json", type=Path, default=None, help="Optional JSON adjacency list file")

    topk_cmd = sub.add_parser("topk", help="Find top K largest elements using a min-heap")
    topk_cmd.add_argument("--nums", nargs="+", type=int, required=True, help="Space-separated integers")
    topk_cmd.add_argument("--k", type=int, required=True, help="Number of top elements")

    win_cmd = sub.add_parser("window", help="Longest subarray length with sum <= budget")
    win_cmd.add_argument("--nums", nargs="+", type=int, required=True, help="Space-separated non-negative integers")
    win_cmd.add_argument("--budget", type=int, required=True, help="Maximum allowed subarray sum")

    return parser


def _load_graph(graph_file: Optional[Path]) -> dict:
    if graph_file is None:
        return DEFAULT_GRAPH
    return json.loads(graph_file.read_text(encoding="utf-8"))


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.algo == "bfs":
            graph = _load_graph(args.graph_json)
            order, trace = bfs_with_trace(graph, args.start)
            print(f"BFS order: {order}")
            for line in trace:
                print(f"  {line}")
            return 0

        if args.algo == "dfs":
            graph = _load_graph(args.graph_json)
            order, trace = dfs_with_trace(graph, args.start)
            print(f"DFS order: {order}")
            for line in trace:
                print(f"  {line}")
            return 0

        if args.algo == "topk":
            top_vals, trace = top_k_elements_with_trace(args.nums, args.k)
            print(f"Top {args.k}: {top_vals}")
            for line in trace:
                print(f"  {line}")
            return 0

        if args.algo == "window":
            best_len, trace = max_subarray_within_budget(args.nums, args.budget)
            print(f"Max window length: {best_len}")
            for line in trace:
                print(f"  {line}")
            return 0

    except (KeyError, ValueError, FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
