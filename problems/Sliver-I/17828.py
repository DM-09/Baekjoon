n, x = map(int, input().split())

l = [0] * n

cur = n * 26

for i in range(n):
  cur -= 26
  for a in range(26):
    l[i] = chr(65+a)
    cur += 1
    if cur >= x: break
  if cur == x: break

if not n <= x <= n*26: exit(print('!'))
for i in l: print(i if i != 0 else 'Z', end='')