i = 1
while 1:
  a, b, c = map(int, input().split())
  if a + b + c == 0: break
  q = 0

  if a == -1:
    s = 'a'
    a = (c*c - b*b) ** .5
    q = a
  if b == -1:
    s = 'b'
    b = (c*c - a*a) ** .5
    q = b
  if c == -1:
    s = 'c'
    c = (a*a + b*b) ** .5
    q = c

  print(f'Triangle #{i}')
  if type(q).__name__ == 'complex' or q == 0: print('Impossible.')
  else: print(f'{s} = {q:.3f}')
  print()
  i += 1