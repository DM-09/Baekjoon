for _ in range(int(input())):
    s = input()
    a = set(list(s))
    if a == set('M') or len(s) < 3: print(-1); continue
    if s.count('MOO'):print(len(s) - 3)
    elif s.count('MOM') or s.count('OOO'): print(len(s) - 2)
    elif s[:3] == 'OOM': print(len(s) - 1)
    else: print(-1)