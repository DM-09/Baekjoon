import sys
input = sys.stdin.readline

n = int(input())
l = list(map(int, input().split()))

a = {i : 0 for i in set(l)}

for i in l: a[i] += 1
for i in a:
  if a[i]-1 > n - a[i]: print('NO'); break
else: print('YES')