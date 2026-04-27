from itertools import *

n, k = map(int, input().split())
antic = set('antic')
words = [set(input()) - antic for _ in range(n)]
al = list('bdefghjklmopqrsuvwxyz')
ans = 0

k -= 5
if k < 0: print(0); exit(0)

for i in set(combinations(al, k)):
  i = set(i)
  ans = max(ans, sum(1 if i >= j else 0 for j in words))
print(ans)