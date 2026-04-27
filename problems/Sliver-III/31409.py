import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
l = []
b = []

for i in range(n):
  c = a[i]
  if c == i+1: l.append(i+1)
  b.append(c)

for i in l:
  b[i-1] = (i+1) % n
  if b[i-1] == 0: b[i-1] = n

print(len(l))
print(*b)