s = list(input())
n = 0

def is_Lucky_String(s):
    pre = ''
    for i in s:
        if pre == i: return 0
        pre = i
    return 1

def permute(arr):
    global n
    result = set()
    c = [0] * len(arr)
    i = 0

    result.add(''.join(arr[:]))
    while i < len(arr):
        if c[i] < i:
            if i % 2 == 0:
                arr[0], arr[i] = arr[i], arr[0]
            else:
                arr[c[i]], arr[i] = arr[i], arr[c[i]]

            cur = ''.join(arr[:])
            if not cur in result and is_Lucky_String(cur): n += 1
            result.add(cur)
            c[i] += 1
            i = 0
        else:
            c[i] = 0
            i += 1
    return result

if is_Lucky_String(s): n += 1
permute(s)

print(n)