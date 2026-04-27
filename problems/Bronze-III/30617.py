import sys
def input(): return sys.stdin.readline().rstrip()

n = 0
pl, pr = 0, 0

for i in range(int(input())):
    l, r = map(int, input().split())

    if l != 0:
        if l == r: n += 1

    if i and l and pl == l: n += 1
    if i and r and pr == r: n += 1

    pl, pr = l, r

print(n)