```python
import sys

def solve():
    R, C = map(int, sys.stdin.readline().split())
    grid = []
    for _ in range(R):
        grid.append(list(map(int, sys.stdin.readline