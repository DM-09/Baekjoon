a, t = map(int, input().split())
p = 10 + 2 * (25 - a + t)
print(0 if p < 0 else p)