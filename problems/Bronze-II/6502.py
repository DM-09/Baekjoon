n = 1
while 1:
  i = input()
  if i == '0': break
  r, w, l = map(int, i.split())
  s = w**2 + l**2
  print(f'Pizza {n} {"does not fit" if (r*2)**2 < s else "fits"} on the table.')
  n += 1