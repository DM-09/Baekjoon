import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
l = []

b = 0
g = []
p = 0
for i in a:
  if i != 0 and p == i:
    l.append(g)
    g = []
  g.append(i)
  p = i
  
l.append(g)

#print(l)

if n == 2 and a[0] == a[1] and a[0] != 0: print(-1); exit()
if len(l) == 2 and l[0][0] != 0 and l[0][0] == l[1][-1]:
  q = l.pop()
  l.append([q[0]]); l.append(q[1:])

print(len(l))
print(*[len(i) for i in l])
print(*range(len(l), 0, -1))