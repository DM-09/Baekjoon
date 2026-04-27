import sys
input = sys.stdin.readline

n = int(input())
ns = list(map(int, input().split()))

q = int(input())

for _ in range(q):
    a = list(map(int, input().split()))
    num = a[0]

    l, r, k = 0, 0, 0

    if num == 1: k = a[3]
    l, r = a[1], a[2]

    if num == 1:
        s = 0

        for i in range(l - 1, r):
            cur = ns[i]
            if cur == k: s += 1

        print(s)
    else:
        for i in range(l - 1, r): ns[i] = 0