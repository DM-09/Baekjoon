ap = int(input()) * 0.01
bp = int(input()) * 0.01
nap = 1 - ap
nbp = 1 - bp

dp = [[[0]*20 for _ in range(20)] for _ in range(19)]

dp[1][0][0] = nap * nbp
dp[1][1][0] = ap * nbp
dp[1][0][1] = nap * bp
dp[1][1][1] = ap * bp

for n in range(1, 18):
  for i in range(19):
    for j in range(19):
      cur = dp[n][i][j]
      dp[n+1][i][j] += cur * nap * nbp
      dp[n+1][i+1][j] += cur * ap * nbp
      dp[n+1][i][j+1] += cur * nap * bp
      dp[n+1][i+1][j+1] += cur * ap * bp

ans = 0
p = [2, 3, 5, 7, 11, 13, 17]

for i in p: ans += sum(dp[18][i])
for j in p:
  for i in range(19): ans += dp[18][i][j]

for i in p:
  for j in p: ans -= dp[18][i][j]

print(ans)