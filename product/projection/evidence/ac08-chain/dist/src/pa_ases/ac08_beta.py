"""AC08 change beta: size limit helper (disjoint module)."""

LIMIT = 1048576

def within_limit(size: int) -> bool:
    return 0 <= size <= LIMIT

