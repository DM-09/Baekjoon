n, l = map(int, input().split())
a = list(map(int, input().split()))

al = 0
last = 0
num = 0

for i in range(n):
    if i >= l:
        al -= a[last] * 0.001
        last += 1
    al = round(al + a[i] * 0.001, 3)
    if al >= 0.129 and al <= 0.138: num += 1

print(num)