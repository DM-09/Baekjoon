n = int(input())
l = sorted(list(map(int, input().split())))

d = {}
box = {}

for i in range(n-1):
  for j in range(i+1, n):
    a, b = l[i], l[j]
    if d.get(a+b, 0) == 0: d[a+b] = []
    d[a+b].append([i,j])


for i in d:
  used = {}
  for j in d[i]:
    a, b = j[0], j[1]
    if used.get(a, 1) == 0 or used.get(b, 1) == 0: continue
      
    if box.get(i, 0) == 0: box[i] = 0
    
    box[i] += l[a] * l[b]
    
    used[b] = 0
    used[a] = 0
    
print(max(box.items(), key=lambda x: x[1])[1])