n, k = map(int, input().split())
a = []
t = k - 1
answer = []

for i in range(n):
    a.append(i + 1)

while a:
    t = t % len(a)
    answer.append(a[t])
    del a[t]
    t = t + k - 1

print("<" + ", ".join(map(str, answer)) + ">")