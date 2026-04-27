mode = 0
ans = 0
k = {0: 1, 1: 2, 2: 0}

input()
for i in list(map(int, input().split())):
  if mode == i:
    mode = k[i]
    ans += 1

print(ans)