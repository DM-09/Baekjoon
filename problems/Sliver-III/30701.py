import sys
input = sys.stdin.readline

n, d = map(int, input().split())
ans = 0

wr = []
mr = []

for _ in range(n):
    a, x = map(int, input().split())
    if a == 2: wr.append(x)
    else: mr.append(x)

mr.sort()
wr.sort(reverse=1)

for i in mr:
    if d > i: d += i; ans += 1
    else:
        while wr:
            d *= wr.pop(); ans += 1
            if d > i: d += i; ans += 1; break
        else: break

print(ans + len(wr))