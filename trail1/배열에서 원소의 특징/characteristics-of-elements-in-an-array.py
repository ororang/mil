list1 = list(map(int,input().split()))


for i in range(len(list1)):
    if list1[i] % 3 == 0:
        if i > 0:
            print(list1[i-1])
        break
