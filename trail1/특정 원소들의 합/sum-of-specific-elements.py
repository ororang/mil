arr = []

for _ in range(4):
    arr.append(list(map(int,input().split())))

_sum = 0
for i in range(4):
    _sum += sum(arr[i][0:i+1])

print(_sum)