n = int(input())
s = input()
f = [0] * n
i = 0

for j in range(1, n):
  while i > 0 and s[i] != s[j]: i = f[i - 1]
  if s[i] == s[j]: i += 1; f[j] = i
  
print(n-f[-1])