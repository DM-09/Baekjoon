n = int(input())
dp = [-1] * 100001

dp[2] = 1
dp[4] = 2
dp[5] = 1

for i in range(6, n+1):
  f, t = dp[i-5], dp[i-2]
  if f == -1 and t == -1: dp[i] = -1
  elif f == -1: dp[i] = 1 + t
  else: dp[i] = 1 + f

print(dp[n])