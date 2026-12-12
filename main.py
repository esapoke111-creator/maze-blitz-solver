from collections import deque
from glob import glob

path = glob("/input/*")[0]
lines = open(path, "rb").read().split(b"\n")
pos = 0
t = int(lines[pos])
pos += 1
out = []

for _ in range(t):
    r, c = map(int, lines[pos].split())
    pos += 1
    grid = b"".join(lines[pos:pos + r])
    pos += r
    start = grid.index(83)  # S
    goal = grid.index(69)   # E
    seen = bytearray(grid)
    seen[start] = 35
    cells = r * c
    dist = [-1] * cells
    dist[start] = 0
    q = deque([start])
    push = q.append
    pop = q.popleft
    ans = -1
    while q:
        cur = pop()
        d = dist[cur] + 1
        col = cur % c
        for nb in (cur - c, cur + c, cur - 1, cur + 1):
            if nb == cur - 1 and col == 0:
                continue
            if nb == cur + 1 and col == c - 1:
                continue
            if 0 <= nb < cells and seen[nb] != 35 and dist[nb] < 0:
                if nb == goal:
                    ans = d
                    q.clear()
                    break
                dist[nb] = d
                seen[nb] = 35
                push(nb)
    out.append(str(ans))

open("/output/" + path.split("/")[-1][:-2] + "out", "w").write("\n".join(out))
