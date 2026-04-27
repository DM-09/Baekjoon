m, h = map(int, input().split())
ans = 0

for _ in range(int(input())):
  c, b = map(int, input().split())
  ans += max(c*m, b*h)

print(ans)