N = int(input())
char = ''
num = 0


def if_next(le, ma):
    if le + 1 > ma:
        return le + 1
    else:
        return le


for i in range(N):
    word = input()
    char = ''
    for c in range(len(word)):
        if len(word) == 1:
            num += 1
            break
        if word[if_next(c, len(word))] in char:
            if char[len(char) -1] != word[if_next(c, len(word))]:
                break
        else:
            char += word[c]
        if c == len(word) - 1:
            num += 1

print(num)