import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
ans = 0

p = 0
q = 0
for i in a:
  if i > p: q += 1
  else:
    ans += ((q-1) * q) // 2
    q = 1
  p = i

print(n+ans+((q-1) * q) // 2)