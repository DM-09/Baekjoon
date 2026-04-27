h, w = map(int, input().split())
n = int(input())
l = []

ans = 0

def isallfit(h, w, x1, y1, x2, y2):
  if (x1 + x2 <= h and max(y1, y2) <= w) or (x1 + x2 <= w and max(y1, y2) <= h):
    return True
  if (y1 + y2 <= h and max(x1, x2) <= w) or (y1 + y2 <= w and max(x1, x2) <= h):
    return True
    
  if (y1 + x2 <= h and max(x1, y2) <= w) or (y1 + x2 <= w and max(x1, y2) <= h):
    return True
  if (y2 + x1 <= h and max(x2, y1) <= w) or (y2 + x1 <= w and max(x2, y1) <= h):
    return True

for _ in range(n):
    r, c = map(int, input().split())
    l.append([r, c])

for i in range(n-1):
    for j in range(i+1, n):
        x1, y1, x2, y2 = *l[i], *l[j]
        if isallfit(h, w, x1, y1, x2, y2):
          ans = max(ans, x1 * y1 + x2 * y2)

print(ans)