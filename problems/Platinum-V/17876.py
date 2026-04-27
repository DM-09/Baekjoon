def check(box):
  for i in range(4):
    for j in range(4):
      a = [list('....'), list('####'), list('....')]
      b = [list('.#.') for _ in 'a' * 4]
      a[0][i] = '#'
      a[2][j] = '#'
      b[i][0] = '#'
      b[j][2] = '#'

      for cur in [a, b]:
        if cur in box or cur[::-1] in box: return False

  for i in [[list('..##'), list('.##.'), list('##..')],
            [list('..##'), list('###.'), list('#...')],
            [list('.#..'), list('###.'), list('..##')],
            [list('##..'), list('.###'), list('.#..')],
            [list('..###'), list('###..')]]:
    j = [q[::-1] for q in i]
    k = [[j[w][q] for w in range(len(i))] for q in range(len(i[0]))]
    l = [q[::-1] for q in k]

    for cur in [i, j, k, l]:
      if cur in box or cur[::-1] in box: return False

  return True

m = [input() for i in 'a'*6]
box = []

for i in range(4):
  for j in range(3): box.append([list(m[i+k][j:j+4]) for k in range(3)])

for i in range(3):
  for j in range(4): box.append([list(m[i+k][j:j+3]) for k in range(4)])

for i in range(5):
  for j in range(2): box.append([list(m[i+k][j:j+5]) for k in range(2)])

for i in range(2):
  for j in range(5): box.append([list(m[i+k][j:j+2]) for k in range(5)])

print('can' + ('not' if check(box) else '') + ' fold')