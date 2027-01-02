n = int(input())
arr = list(map(int, input().split()))

def jeoldae(list1):
    for i in range(len(list1)):
        list1[i] = abs(list1[i])
    return list1

for i in jeoldae(arr):
    print(i,end=' ')