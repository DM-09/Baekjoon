for _ in range(int(input())):
  miss = ''
  j = input().lower()
  for i in range(97, 123):
    if j.count(chr(i)) == 0: miss += chr(i)
  if len(miss): print('missing', miss)
  else: print('pangram')