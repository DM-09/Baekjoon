n = int(input())
h = list(map(int, input().split()))
ans = 0

for i in range(n):
  if h[i] == 0: continue
  cur = h[i]
  ans += 1

  for j in range(i, n):
    if h[j] == cur:
      h[j] = 0
      cur -= 1
      if cur == 0: break
print(ans)