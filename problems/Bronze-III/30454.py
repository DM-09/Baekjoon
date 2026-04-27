n, l = map(int, input().split())
a = {}

for _ in range(n):
    s = input().split('0')
    st = len(s) - s.count('')

    try: a[st] += 1
    except: a[st] = 1

m, val = 0, n

for i, v in a.items():
    if i > m: m = i; val = v

print(m, val)