import sys
N, M = sys.stdin.readline().split()
web = []
password = []

for i in range(int(N)):
    inp = sys.stdin.readline().split()
    web.append(inp[0])
    password.append(inp[1])

for s in range(int(M)):
    site = sys.stdin.readline().split('\n')
    print(password[web.index(site[0])])