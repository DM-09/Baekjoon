while 1:
  a, b, c = map(int, input().split())
  if a + b + c == 0: break
  s = len(set([a, b, c]))
  m = max(a, b, c)

  if m >= (a + b + c - m): print('Invalid')
  elif s == 1: print('Equilateral')
  elif s == 2: print('Isosceles')
  else: print('Scalene')