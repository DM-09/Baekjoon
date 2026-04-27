from collections import deque
import sys

input = sys.stdin.readline

n, m = map(int, input().split())
field = []
point = []
max_year = 0

for i in range(n):
  inp = list(map(int, input().split()))
  for j in range(m):
    if inp[j] != 0:
      max_year = max(max_year, inp[j])
      point.append([i, j])
  field.append(inp)

t = 1
while True:
  new = []
  q = []
  for x, y in point:
    ice_num = 0
    for px, py in [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]:
      if field[px][py] == 0: ice_num += 1
    q.append([x, y, ice_num])

  for x, y, v in q:
    field[x][y] -= v
    if field[x][y] <= 0:
      field[x][y] = 0
    else:
      new.append([x, y])

  point = new
  if len(point) == 0: exit(print(0))

  exp = deque([point[0]])
  history = {}

  while exp:
    x, y = exp.popleft()
    history[(x, y)] = True
    for px, py in [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]:
      if field[px][py] != 0:
        if not history.get((px, py), False): exp.appendleft([px, py])

  if len(point) != len(history): exit(print(t))
  t += 1