n = int(input())
s = input()

for _ in range(min(s.count('C'), s.count('P'))):
 s = s.replace('P', '@', 1)
 s = s.replace('C', '*', 1)
 
s = s.replace('@', 'C')
s = s.replace('*', 'P')

print(s)