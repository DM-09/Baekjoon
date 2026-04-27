s = input()
box = []
set_num = 0
ans = 0
pre = 0
bs = 0

for i in range(len(s)):
  a = s[i]
  num = 0

  if a == 'S': num = 10; bs += 1
  elif a == 'P': num = 10 - pre
  else:
    if a != '-': num = int(a)

  if (i+bs) % 2: set_num += 1

  ans += num
  pre = num

  for _ in range(len(box)):
    j = box.pop()
    if j in 'PJ': ans += num
    elif j == 'S': ans += num; box.append('J')

  if set_num >= 10: continue
  if a in 'SP': box.append(a)

print(ans)