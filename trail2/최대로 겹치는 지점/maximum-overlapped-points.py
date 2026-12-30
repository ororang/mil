n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]

list1 = [0]*100

for i in range(n):
    start, end = segments[i][0], segments[i][1]
    for j in range(start-1,end):
        list1[j] += 1
print(max(list1))