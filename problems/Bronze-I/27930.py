import sys
input = sys.stdin.readline

inp = input()
y = ['Y', 'O', 'N', 'S', 'E', 'I']
k = ['K', 'O', 'R', 'E', 'A']

for i in inp:
    if i == y[0]:
        y.remove(y[0])
    if i == k[0]:
        k.remove(k[0])

    if not y:
        print('YONSEI')
        break
    if not k:
        print('KOREA')
        break
