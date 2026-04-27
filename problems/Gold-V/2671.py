import re
s = input()
print('SUBMARINE' if re.compile('^(100+1+|01)+$').match(s) else 'NOISE')