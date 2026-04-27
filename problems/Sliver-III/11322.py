from collections import deque

def f(n):
  l = deque(['1'])
  while l:
    a = l.pop()
    if int(a) % n == 0: return a
    l.appendleft(a+'0')
    l.appendleft(a+'1')

for _ in range(int(input())): print(f(int(input())))