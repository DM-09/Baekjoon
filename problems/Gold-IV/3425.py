e = 'ERROR'

def calc(cmd, num):
  stk = [num]
  for i in cmd:
    a, b = 0, 0
    #print(stk, i)
    if i == 'POP':
      if stk: stk.pop(); continue
      return e
    elif i == 'INV':
      if stk: stk[-1] *= -1; continue
      return e
    elif i == 'DUP':
      if stk: stk.append(stk[-1]); continue
      return e
    elif i[:3] == 'NUM': stk.append(int(i.split()[1])); continue

    if len(stk) < 2: return e
    a, b = stk.pop(), stk.pop()

    # a 가 첫번쨰
    # b 가 두번쨰

    if i == 'SWP': stk.append(a); stk.append(b)
    elif i == 'ADD': stk.append(a+b)
    elif i == 'SUB': stk.append(b-a)
    elif i == 'MUL': stk.append(a*b)
    elif i == 'DIV':
      if a == 0: return e
      stk.append(int(b / a))
    elif i == 'MOD':
      if a == 0: return e
      mul = 1
      if b < 0: mul = -1
      stk.append(abs(b) % abs(a) * mul)
      #print(b, a, b % a, a % b, 7 % 10)
    if abs(stk[-1]) > 10 ** 9: return e

  if len(stk) == 1: return stk[0]
  return e

q = 0
while 1:
  cmd = []
  while 1:
    inp = input()
    if inp == 'QUIT': exit(0)
    if inp == 'END': break
    if inp != '': cmd.append(inp)

  if q: print()
  for _ in range(int(input())): print(calc(cmd, int(input())))
  q = 1