n, m = map(int, input().split())
area = []
p = []
ans = 0

for i in range(n):
  inp = input()
  for j in range(m):
    if inp[j] == '#': p.append([i, j])
  area.append(inp)

for i in p:
  box = [[-1, -1], [-1, 0], [0, 1], [1, 0], [1, -1], [0, -1]]
  if i[0] % 2: box = [[-1, 0], [-1, 1], [0, 1], [1, 1], [1, 0], [0, -1]]
  for j in box:
    try:
      a, b = i[0]+j[0], i[1]+j[1]
      if a >= 0 and b >= 0 and area[a][b] == '.': ans += 1
    except: pass

print(ans)