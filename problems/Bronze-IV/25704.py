n = int(input())
p = int(input())

l = [p-500, p*.9, p-2000, p*.75]

if n < 5: l = [p]
elif 5 <= n < 10: l = l[:1]
elif 10 <= n < 15: l = l[:2]
elif 15 <= n < 20: l = l[:3]

print(int(max(min(l), 0)))
