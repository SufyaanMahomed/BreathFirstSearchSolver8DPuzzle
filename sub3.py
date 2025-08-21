import sys
from collections import deque

# Read input
start = input()
goal = input()

# Precompute valid swaps (neighbors) for each blank index in a 3x3 grid
neighbors = {
    0: (1, 3),
    1: (0, 2, 4),
    2: (1, 5),
    3: (0, 4, 6),
    4: (1, 3, 5, 7),
    5: (2, 4, 8),
    6: (3, 7),
    7: (4, 6, 8),
    8: (5, 7),
}

def bfs_shortest_cost(start: str, goal: str) -> int:
    if start == goal:
        return 0
    q = deque([start])
    seen = {start: 0} #State : distance 

    while q:
        cur = q.popleft()
        dist = seen[cur]
        blankPos = cur.index('#')  
        #for every neighbor add to deque
        for nb in neighbors[blankPos]:
            lst = list(cur)
            lst[blankPos], lst[nb] = lst[nb], lst[blankPos]
            nxt = ''.join(lst)
            if nxt not in seen:
                if nxt == goal:
                    return dist + 1
                seen[nxt] = dist + 1
                q.append(nxt)
    return -1  # should not happen if solvable

print(bfs_shortest_cost(start, goal))
