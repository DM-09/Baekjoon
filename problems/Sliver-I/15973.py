box = set()
x1, y1, x2, y2 = map(int, input().split()) # 왼쪽 아래, 오른쪽 위
x3, y3, x4, y4 = map(int, input().split())

# a, b는 각각의 꼭짓점 좌표를 포함한 리스트
# 순서: [왼쪽 아래, 왼쪽 위, 오른쪽 아래, 오른쪽 위]
a = [(x1, y1), (x1, y2), (x2, y1), (x2, y2)]
b = [(x3, y3), (x3, y4), (x4, y3), (x4, y4)]


def isPoint(a, b): #b와 a가 꼭짓점으로만 만난다
  bottomY, topY, leftX, rightX = a[0][1], a[1][1], a[0][0], a[2][0]
  xo1 = b[0][0] == rightX or b[2][0] == leftX
  xo2 = b[1][1] == bottomY or b[0][1] == topY
  if b[1][1] == bottomY and xo1: return True
  if b[0][1] == topY and xo1: return True
  if b[2][0] == leftX and xo2: return True
  if b[0][0] == rightX and xo2: return True
  return False

def isLine(a, b): # b가 a에 걸친다
  bottomY, topY, leftX, rightX = a[0][1], a[1][1], a[0][0], a[2][0]
  xo1 = b[0][0] <= rightX or b[2][0] >= leftX
  xo2 = b[1][1] >= bottomY or b[0][1] <= topY
  if b[1][1] == bottomY and xo1: return True
  if b[0][1] == topY and xo1: return True
  if b[2][0] == leftX and xo2: return True
  if b[0][0] == rightX and xo2: return True
  return False

def isNull(a, b): # NULL
  bottomY, topY, leftX, rightX = a[0][1], a[1][1], a[0][0], a[2][0]
  if (b[2][0] < leftX or b[0][0] > rightX): return True
  if (b[1][1] < bottomY or b[0][1] > topY): return True
  return False


if isNull(a, b) or isNull(b, a): print('NULL')
elif isPoint(a, b) or isPoint(b, a): print('POINT')
elif isLine(a, b) or isLine(b, a): print('LINE')
else: print('FACE')