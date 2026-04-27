for _ in range(int(input())):
  a1, p1 = map(int, input().split())
  a2, p2 = map(int, input().split())

  if a1 > a2*a2*3.141592: print('Slice of pizza')
  else: print('Whole pizza')
