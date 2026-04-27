l = []

for _ in range(int(input())):
    s = input()
    if len(s) == 3: l.append(s)

l.sort()
print(l[0])