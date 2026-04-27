for _ in range(int(input())):
  i = input().replace(' ','').lower()
  a = 0
  for j in 'aeiou': a += i.count(j)
  print(len(i)-a, a)
