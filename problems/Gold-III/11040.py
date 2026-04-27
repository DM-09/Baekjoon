def calc(l):
  dots = [i.count('.') for i in l]
  lvl, mode = 0, 1
  tmp = []

  if not l: return
  if len(l) == 1: return l[0]

  for i in range(len(l)):
    c = dots[i]
    if c > lvl: tmp = [i]; lvl = c; mode = 1
    elif mode and c == lvl: tmp.append(i)
    else: mode = 0

  tmp.append(tmp[0]-1)
  p = l[tmp[-1]]
  val = 1

  if '*' in p:
    for i in tmp[:-1]: val *= int(l[i][lvl:])
  else:
    val = sum(int(l[i][lvl:]) for i in tmp[:-1])

  new = []
  for i in range(len(l)):
    if i == tmp[-1]: new.append('.'*(lvl-1)+str(val))
    elif not i in tmp: new.append(l[i])

  if len(new) == 1: return new[0]
  return calc(new)


while 1:
  n = int(input())
  if n == 0: break

  s = [input() for _ in range(n)]
  print(calc(s))