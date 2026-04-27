from math import gcd

def f(a, b):
  if a % b == 0: return a//b
  x = gcd(a, b)
  sign = '-' if a*b < 0 else ''
  return f'{sign}{abs(a//x)}/{abs(b//x)}'

x1, y1 = 0, 0
x2, y2 = 0, 0

for _ in range(4):
  x, y = map(int, input().split())
  x1 += x
  y1 += y

for _ in range(4):
  x, y = map(int, input().split())
  x2 += x
  y2 += y

grad_x = x2 - x1
grad_y = y2 - y1

a = y1 * grad_x - x1 * grad_y
b = grad_x * 4

print(f(grad_y, grad_x), f(a, b))