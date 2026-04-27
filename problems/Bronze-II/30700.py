s = input()
n = 0
mode = 0
k = 'KOREA'

for i in s:
    if k[mode] == i:
        mode += 1
        if mode == 5: mode = 0
        n += 1

print(n)