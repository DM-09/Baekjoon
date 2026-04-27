from heapq import heappush, heappop
from collections import defaultdict as ddict
from sys import stdin
import math

input = stdin.readline

v, e = map(int, input().split())
k = int(input())

graph = ddict(list)

heap = [(0, k)]
go_graph = [math.inf] * (v + 1)
go_graph[k] = 0

for _ in range(e):
  u, v, w = map(int, input().split())
  graph[u].append((v, w))

while heap:
  weight, node = heappop(heap)
  
  if weight > go_graph[node]: continue
    
  for i, w in graph[node]:
    total_distance = weight + w
    if total_distance < go_graph[i]:
      go_graph[i] = total_distance
      heappush(heap, (total_distance, i))

for i in go_graph[1:]:
  print(str(i).upper())