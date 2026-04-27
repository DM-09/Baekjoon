def check(n):
    strn = str(n)
    strlen = len(strn)
    index = 0
    while index < strlen and strn[index] != '2':
        index += 1
    if index == strlen:
        return False
    while index < strlen and strn[index] != '0':
        index += 1
    if index == strlen:
        return False
    while index < strlen and strn[index] != '2':
        index += 1
    if index == strlen:
        return False
    while index < strlen and strn[index] != '3':
        index += 1
    if index == strlen:
        return False
    return True


N = int(input())

count = 0

for i in range(1, N + 1):
    if check(i):
        count += 1

print(count)
