for i in range(1000000):
    a, b = input().split()
    a, b = int(a), int(b)

    if a + b == 0:
        break
    else:
        print(a + b)
        