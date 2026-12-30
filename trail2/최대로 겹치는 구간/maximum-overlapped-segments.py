n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]

list1 = [0] * 400
for i in range(n):
    start, end = segments[i][0], segments[i][1]
    for j in range(start, end):
        list1[j] += 1
for i in segments:
    for j in range(n-1):
        if segments[j][1] == segments[j+1][0]:
            list1[segments[j][1]-1] -= 1
print(max(list1))
