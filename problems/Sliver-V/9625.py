a, b = 0, 1
k = int(input())

for i in range(1, k):
  tmp = a
  a = b
  b += tmp

print(a, b)