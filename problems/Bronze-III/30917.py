x, y = 0, 0

for a in range(9):
    print("? A", a + 1, flush=True)
    if int(input()): x = a; break

for b in range(9):
    print("? B", b + 1, flush=True)
    if int(input()): y = b; break

print('!', x + y + 2)