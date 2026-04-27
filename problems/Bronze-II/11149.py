for _ in range(int(input())):
  inp = input().lower().split()
  s = ''
  for i in inp:
    a = 0
    for j in i: a += ord(j)-ord('a')
    s += chr(ord('a')+(a%27))
  print(s.replace('{', ' '))