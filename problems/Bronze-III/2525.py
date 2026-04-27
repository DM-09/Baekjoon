import math

a, b = input().split()
a, b = int(a), int(b)

c = int(input())

added = (a * 60) + b + c

H = math.floor(added / 60)
M = added % 60

if H >= 24:
    H = H -24
if M >= 60:
    M = M - 60

print(H, M)
