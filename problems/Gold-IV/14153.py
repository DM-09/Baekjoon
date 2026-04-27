n = int(input())
s = ['/\\', '/__\\']
b = 2**n-1
t = 1

while t < n:
  a = len(s[-1])-2
  l = s[:]
  for i in s: l.append(i+'.'*a+i);a-=2
  s = l
  t += 1

for i in s:print('.'*b+i);b-=1