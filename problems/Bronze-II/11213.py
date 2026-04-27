from collections import defaultdict as dd
n = int(input())
a = dd(list)
b = list(map(int, input().split()))

for i in range(len(b)):
  a[b[i]].append(i+1)

for i, j in sorted(a.items())[::-1]:
  if len(j) == 1: exit(print(j[0]))
print('none')