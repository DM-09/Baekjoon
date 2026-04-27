from collections import *
d = defaultdict(int)

for i in range(int(input())): d[input()] = 1

for i in d:
  if d.get(i[::-1], 0): print(len(i), i[len(i)//2]); break