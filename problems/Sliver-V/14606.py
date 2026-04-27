num = int(input())
if num == 1: exit(print(0))
dp = [0]*11

for i in range(2, num+1):
  h = i//2
  if i % 2: dp[i] = dp[h] + dp[h+1] + h*(h+1)
  else: dp[i] = 2 * dp[h] + h*h

print(dp[num])