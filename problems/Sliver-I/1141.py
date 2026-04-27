n = int(input())
l = list(set([input() for _ in range(n)]))
a = set()

for i in l:
  for j in l:
    if i != j and i == j[:len(i)]: a.add(i); break

print(len(l) - len(a))