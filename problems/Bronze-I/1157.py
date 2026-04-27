word = input().upper()

al = ['A', 'B', "C", "D", "E", "F", "G", "F", "I", "J", "K", "L", "M",
      "N", "O", "P", "Q", 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', ]
fl = []
sl = []

for i in range(len(word)):
    fl.append(word[i])

    try:
        al.remove(word[i])
    except ValueError:
        fl.remove(word[i])

for e in range(len(fl)):
    sl.append(word.count(fl[e]))

max_num = max(sl)

for s in range(len(sl)):
    if sl[s] == max_num and s != sl.index(max_num):
        print('?')
        exit(0)

print(fl[sl.index(max_num)])
