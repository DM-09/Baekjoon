n = int(input())
dp = [[[0 for _ in[0]*4] for _ in [0]*3] for _ in [0] * (n+1)]

dp[1][0][0] = 1
dp[1][1][0] = 1
dp[1][0][1] = 1

for i in range(1, n):
  dp[i+1][0][0] = dp[i][0][0] + dp[i][0][1] + dp[i][0][2]
  dp[i+1][1][0] = dp[i][1][0] + dp[i][1][1] + dp[i][1][2] + dp[i][0][0] + dp[i][0][1] + dp[i][0][2]
  
  dp[i+1][0][1] = dp[i][0][0]
  dp[i+1][1][1] = dp[i][1][0]
  
  dp[i+1][0][2] = dp[i][0][1]
  dp[i+1][1][2] = dp[i][1][1]
  
print(sum(list(map(lambda x: sum(x), dp[n]))) % 1000000)