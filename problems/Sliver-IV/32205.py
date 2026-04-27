from sys import stdin
from collections import defaultdict as dd

input = stdin.readline
n = int(input())
l = dd(list)

for _ in range(n):
  a, b, c = map(int, input().split())
  tri = [a, b, c]
  l[a].append(tri)
  l[b].append(tri)
  l[c].append(tri)

for i in l:
  i = l[i]
  if len(i) > 1:
    for q in range(len(i)):
      for w in range(q + 1, len(i)):

        l1, l2 = i[q], i[w]
        if len(set(l1)) == len(set(l2)): exit(print(1))
        if len(s := list(set(l1 + l2))) < len(set(l1)) + len(set(l2)):
          if len(s) == 1: exit(print(0))
          for r in range(len(s)):
            q = []
            for w in range(len(s)):
              if w == r: continue
              q.append(s[w])
            a, b, c, d = q
            if max(a, b, c, d) < (a + b + c + d - max(a, b, c, d)): exit(print(1))

print(0)