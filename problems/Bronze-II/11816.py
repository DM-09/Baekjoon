i = input()
n = 10
if len(i) > 2 and i[1] == 'x': n = 16
elif i[0] == '0': n = 8
print(int(i,n))