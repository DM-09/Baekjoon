n = int(input())
t = list(map(int, input().replace('-1', input()).split()))
t.sort()

def f(left, right, mid, s=[]):
  if len(left) == 1: s.append(left[0])
  else:
    n = len(left)
    f(left[:n//2], left[n//2+1:], left[n//2], s)

  if len(right) == 1: s.append(right[0])
  else:
    n = len(right)
    f(right[:n//2], right[n//2+1:], right[n//2], s)

  s.append(mid)
  return s

print(*f(t[:n//2], t[n//2+1:], t[n//2]))