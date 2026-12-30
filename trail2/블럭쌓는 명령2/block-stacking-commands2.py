n, k = map(int, input().split())
commands = [tuple(map(int, input().split())) for _ in range(k)]

list1 = []
for i in range(n):
    list1.append(0)

for i in range(k):
    start, end = commands[i][0], commands[i][1]
    for j in range(start-1,end):
        list1[j] += 1
print(max(list1))



