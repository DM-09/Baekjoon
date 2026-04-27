n = int(input())
all_points = []

points_x = []
points_y = []

midx, midy = 0, 0
ans = 0

for _ in range(n):
  x, y = map(int, input().split())
  points_x.append(x)
  points_y.append(y)
  all_points.append([x, y])

midx = sorted(points_x)[n//2]
midy = sorted(points_y)[n//2]

for x, y in all_points: ans += abs(midx - x) + abs(midy - y)
print(ans)