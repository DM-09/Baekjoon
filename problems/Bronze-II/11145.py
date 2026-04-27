for _ in range(int(input())):
  i = input().strip()
  if len(i) == 0:
    print('invalid input')
    continue
  for j in i:
    if not j.isnumeric():
      print('invalid input')
      break
  else: print(int(i))