n, m = map(int, input().split())

l = [n]

while l:
    cur = l.pop()
    a, b = 0, 0
    if cur % 2: cur -= 1; b += 1
    c = cur // 2

    a += c; b += c

    if a == m or a+1 == m or n == m: print('YES'); break
    if m < a: l.append(a)
else: print('NO')