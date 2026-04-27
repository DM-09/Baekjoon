from collections import *
n, m = map(int, input().split())
d = defaultdict(list)

for _ in range(n):
  inp = input().split()
  d[inp[2]+inp[3]+inp[4]].append(inp[1])

for _ in range(m):
  f = input().replace(' ', '')
  l = d[f]

  if len(l) > 1: print('?')
  elif len(l) == 1: print(*l)
  else: print('!')