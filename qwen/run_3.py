import sys

def solve():
    R, C = map(int, sys.stdin.readline().split())
    T = []
    for _ in range(R):
        T.append(list(map(int, sys.stdin.readline().