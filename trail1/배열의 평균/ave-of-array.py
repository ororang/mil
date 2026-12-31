arr = []
for _ in range(2):
    arr.append(list(map(int, input().split())))
print(sum(arr[0]) / 4, sum(arr[1]) / 4)
print((arr[0][0] + arr[1][0]) / 2, (arr[0][1] + arr[1][1]) / 2, (arr[0][2] + arr[1][2]) / 2, (arr[0][3] + arr[1][3]) / 2)
print(f'{((sum(arr[0]) + sum(arr[1]))/8):.1f}')

