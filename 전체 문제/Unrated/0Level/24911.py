temoji = '👩‍🏫 👨‍🏫 🧑‍🏫 👩🏻‍🏫 👨🏻‍🏫 🧑🏻‍🏫 👩🏼‍🏫 👨🏼‍🏫 🧑🏼‍🏫 👩🏽‍🏫 👨🏽‍🏫 🧑🏽‍🏫 👩🏾‍🏫 👨🏾‍🏫 🧑🏾‍🏫 👩🏿‍🏫 👨🏿‍🏫 🧑🏿‍🏫'
emoji = {
  '🥇': '1', '🥈': '2', '🥉': '3', '🎱': '8', '🎰': '777', '🏪': '24',
  '📅': '17', '📆': '17', '': '109', '💯': '100', '🔞': '18', '🔂': '1',
  '0️⃣': '0', '1️⃣': '1', '2️⃣': '2', '3️⃣': '3', '4️⃣': '4', '5️⃣': '5', '6️⃣': '6',
  '7️⃣': '7', '8️⃣': '8', '9️⃣': '9', '🔟': '10', '🔢': '1234', '🏎️': '3', '📟': '40404'
}

l = '📟 5  🔢 4  🎰 3   3  💯 3  🏪 2  👩‍🏫 2  🔞 2  📆 2  🔟 2'
t = temoji

for i in emoji: t += f' {i}'
for i in temoji.split(): emoji[i] = '22'

def encode(s):
  r = ''
  for i in t.split(): s = s.replace(i, f' {i} ')
  for i in s.split(): r += emoji[i]
  return r

def frep(s, f, rep, n):
  st, f, lf, num = [], list(f), len(f), 0
  for i in s:
    st.append(i)
    if st[-lf:] == f:
      for _ in range(lf): st.pop()
      st.append(rep)
      num += n
  return [''.join(st), num]


a = encode(input())
b = encode(input())
apb = str(int(a) + int(b))

k = [0, '']
q = 0

for i in l.split('  '):
  i, num = i.split()
  n, s, r = 0, apb, frep(apb, emoji[i], i, int(num))
  s = r[0]; n += r[1]

  for j in l.split('  '):
    j, num = j.split()
    r = frep(s, emoji[j], j, int(num))
    s = r[0]; n += r[1]
  k = max([n, s], k)

s = k[1]
for i in '0️⃣ 1️⃣ 2️⃣ 3️⃣ 4️⃣ 5️⃣ 6️⃣ 7️⃣ 8️⃣ 9️⃣'.split():
  n = emoji[i]
  s = frep(s, n, i, 0)[0]

print(s)
