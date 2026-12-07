import heapq
from collections import deque
from typing import Dict, List, Set, Tuple


# Use a FIFO queue so nodes are visited level-by-level (shortest unweighted hops first)
def bfs_with_trace(graph: Dict[str, List[str]], start: str) -> Tuple[List[str], List[str]]:
    if start not in graph:
        raise KeyError(f"Start node '{start}' not in graph.")

    visited: Set[str] = {start}
    queue: deque[str] = deque([start])
    order: List[str] = []
    trace: List[str] = []

    while queue:
        current = queue.popleft()
        order.append(current)
        trace.append(f"pop={current} -> order={order}, queue={list(queue)}")

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order, trace


# Use a LIFO stack so exploration goes deep down a branch before backtracking
def dfs_with_trace(graph: Dict[str, List[str]], start: str) -> Tuple[List[str], List[str]]:
    if start not in graph:
        raise KeyError(f"Start node '{start}' not in graph.")

    visited: Set[str] = set()
    stack: List[str] = [start]
    order: List[str] = []
    trace: List[str] = []

    while stack:
        current = stack.pop()
        if current in visited:
            continue

        visited.add(current)
        order.append(current)
        trace.append(f"visit={current} -> order={order}, stack={list(stack)}")

        # Push neighbors in reverse so alphabetical order is visited first on pop
        for neighbor in reversed(graph.get(current, [])):
            if neighbor not in visited:
                stack.append(neighbor)

    return order, trace


# Maintain a min-heap of size k so the smallest element in heap[0] acts as the gatekeeper
def top_k_elements_with_trace(nums: List[int], k: int) -> Tuple[List[int], List[str]]:
    if k <= 0:
        raise ValueError("k must be a positive integer.")

    heap: List[int] = []
    trace: List[str] = []

    for idx, value in enumerate(nums):
        if len(heap) < k:
            heapq.heappush(heap, value)
            trace.append(f"step={idx} val={value} -> pushed, heap={sorted(heap)}")
        elif value > heap[0]:
            popped = heapq.heapreplace(heap, value)
            trace.append(f"step={idx} val={value} -> replaced {popped}, heap={sorted(heap)}")
        else:
            trace.append(f"step={idx} val={value} -> skipped (<= min {heap[0]})")

    return sorted(heap, reverse=True), trace


# Expand the right pointer and shrink the left pointer when window sum exceeds target
def max_subarray_within_budget(nums: List[int], budget: int) -> Tuple[int, List[str]]:
    if budget < 0:
        raise ValueError("Budget cannot be negative.")

    left = 0
    current_sum = 0
    best_len = 0
    trace: List[str] = []

    for right, value in enumerate(nums):
        current_sum += value

        while current_sum > budget and left <= right:
            current_sum -= nums[left]
            left += 1

        if current_sum <= budget:
            window_len = right - left + 1
            best_len = max(best_len, window_len)

        trace.append(
            f"right={right} left={left} sum={current_sum} best_len={best_len}"
        )

    return best_len, trace
