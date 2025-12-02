"""
Given a list of intervals [[start, end], ...] (numbers / integers / timestamps),
merge all overlapping intervals and return a list of disjoint intervals sorted by start.

Problem:
- Input: list of intervals where each interval is [start, end] and start <= end.
- Output: a new list where all overlapping intervals have been merged.

Examples:
    Input:  [[1,3],[2,6],[8,10],[15,18]]
    Output: [[1,6],[8,10],[15,18]]

    Input:  [[1,4],[4,5]]
    Output: [[1,5]]   # touching intervals are merged

Approach (simple explanation):
1. If the list is empty, return it.
2. Sort intervals by start time.
3. Iterate through sorted intervals and keep a `merged` list:
   - If current interval's start <= last merged interval's end -> they overlap:
     update the last merged interval's end = max(last_end, current_end)
   - Else: append current interval as a new disjoint interval.
4. Return `merged`.

Complexity:
- Time: O(n log n) due to sorting.
- Space: O(n) worst-case for the output list (not counting input).

Edge cases:
- Empty input list -> return []
- Single interval -> return same interval
- Intervals that touch (end == next start) are treated as overlapping and merged
- Intervals may not be given in order; sorting handles that

Below is a straightforward implementation with type hints.
"""
from typing import List

def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """
    Merge overlapping intervals.

    Args:
        intervals: list of [start, end] intervals (start <= end)

    Returns:
        list of merged disjoint intervals sorted by start
    """
    if not intervals:
        return []

    # Sort by start time (and end time as tiebreaker)
    intervals.sort(key=lambda x: (x[0], x[1]))

    merged: List[List[int]] = []
    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            # no overlap, append a copy
            merged.append([start, end])
        else:
            # overlap -> merge by extending the end if needed
            merged[-1][1] = max(merged[-1][1], end)

    return merged

# Optional: small wrapper class to match common practice in algorithm repos
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        return merge_intervals(intervals)
