# Python Data Structures Visual Lab

Interactive step-by-step CLI trace runner for core Python data structures and algorithms: Breadth-First Search (`deque`), Depth-First Search (stack), Top-K selection (`heapq`), and sliding window subarray bounds.

## What This Project Covers

- **BFS vs. DFS State Transitions:** Inspecting queue vs. stack contents at every step on directed/undirected graphs.
- **Heap Bounds (`heapq`):** Maintaining a fixed-size `k` min-heap in `O(n log k)` time.
- **Two-Pointer Sliding Window:** Expanding and shrinking window boundaries in `O(n)` time.

## Commands

```bash
python -m ds_lab.cli bfs --start A
python -m ds_lab.cli dfs --start A
python -m ds_lab.cli topk --nums 12 4 99 23 7 55 --k 3
python -m ds_lab.cli window --nums 2 1 5 1 3 2 --budget 7