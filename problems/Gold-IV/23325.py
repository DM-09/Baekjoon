calc = {"+-": 1, "++": 10, "++-": 11, "--": -1, "-+": -10, "-+-": -11}

inp = '+' + input() + ' '
str_len = len(inp) - 2
minf = float('-inf')
dp = [minf] * (str_len + 2)

dp[0] = 0

for i in range(str_len):
  cur = dp[i]
  if cur == minf: continue
  cut1, cut2 = inp[i:i + 2], inp[i:i + 3]
  if calc.get(cut1, 0) and dp[i + 2] < (d := calc[cut1] + cur): dp[i + 2] = d
  if calc.get(cut2, 0) and dp[i + 3] < (d := calc[cut2] + cur): dp[i + 3] = d

print(dp[-1])