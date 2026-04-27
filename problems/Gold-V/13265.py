import sys
from collections import deque
input = sys.stdin.readline

def bfs(root, graph, colored):       
  # 색은 0 혹은 1 로 표현
  todo = deque()
  todo.append((root, 0))# BFS 위한 덱, 요소는 튜플로 노드 정보와 색 정보

  while todo:                        # BFS 에 방문할 노드가 있을경우 while
    cnode, color = todo.popleft()      # 방문할 노드중 가장 왼쪽을 팝

    for cur in graph[cnode]:
      if colored[cur] == -1:
        colored[cur] = +(color==0)
        todo.append((cur, +(color==0)))
               # 첫 방문
      elif colored[cur] == color: return (colored, False)
        # 두 번째 방문
  return (colored, True)
    

for _ in range(int(input())):
  n, m = map(int, input().split())
  graph = {i+1: [] for i in range(n)}
  colored = [-1] * (n+1)
  r = 2

  for _ in range(m):
    x, y = map(int, input().split())
    graph[x].append(y)
    graph[y].append(x)

  for root in range(n): # 각각의 노드들을 색칠해본다
    if colored[root+1] != -1: continue
    colored[root+1] = 0
    new_colored, result = bfs(root+1, graph, colored)
    colored = new_colored
    if result == False: r = 0; break
  
  print('impossible'[r:])