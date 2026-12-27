list1 = list(map(int,input().split()))
count = list1.count(0)
index_zero = list1.index(0)
print(list1[index_zero-1]+list1[index_zero-2]+list1[index_zero-3])