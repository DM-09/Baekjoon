n = int(input())
if n == 1: print(1)
else:
  f1, f2 = 0, 1
  for i in range(n-1):
    t = f1 + f2
    f1 = f2
    f2 = t
  print(f2)