"""Index vs full scan: find one user among 200,000 rows."""
import time
from bisect import bisect_left
from typing import List, Tuple

Row = Tuple[int, str]


def full_scan(rows: List[Row], user_id: int) -> int:
    """Look at rows one by one. Returns how many rows were checked."""
    for checked, (uid, _) in enumerate(rows, start=1):
        if uid == user_id:
            return checked
    return len(rows)


def build_index(rows: List[Row]) -> List[int]:
    """A sorted list of ids, like the sorted structure behind a real database index."""
    return sorted(uid for uid, _ in rows)


def indexed_lookup(index: List[int], user_id: int) -> bool:
    i = bisect_left(index, user_id)  # binary search: about 18 steps for 200,000 rows
    return i < len(index) and index[i] == user_id


if __name__ == "__main__":
    rows: List[Row] = [(i, f"user{i}") for i in range(200_000)]
    target = 199_999  # worst case for a scan: the last row
    index = build_index(rows)

    t0 = time.perf_counter()
    checked = full_scan(rows, target)
    scan_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    found = indexed_lookup(index, target)
    index_time = time.perf_counter() - t0

    print(f"Full scan : checked {checked:,} rows in {scan_time * 1000:.2f} ms")
    print(f"Index     : found={found} in {index_time * 1000:.4f} ms")
    print("Trade-off : the index costs memory and must be updated on every write.")
