n = int(input())
k = 1
m = 1 + n*2

for i in range(1, n*2+1):
  c = (m - 2 - k) // 2
  print(' '*(n*2-i)+'*'+' '*i+' '*c+'*'+' '*k+'*'+' '*c)
  if i > n: k -= 2
  elif i < n: k += 2