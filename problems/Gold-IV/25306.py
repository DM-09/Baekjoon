def xor(a, b):
  x = a
  for i in range(a+1, b+1):
    x ^= i
  return x

a, b = map(int, input().split())

if b % 2 == 0 and (b//2) % 2:
  start = 2
  if a % 4 == 0: start += a
  else: start += a+4-a%4
  print(xor(a, start-1)^b)
elif b % 2 == 0: print(xor(a, a+3-a%4)^b)
elif b % 2 and (b-1)//2 % 2:
  start = 2
  if a % 4 == 0: start += a
  else: start += a+4-a%4
  print(xor(a, start-1)^(b-1)^b)
else: print(xor(a, a+3-a%4)^(b-1)^b)