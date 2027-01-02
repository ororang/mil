import copy

A = input()

list1 = []

for i in A:
    list1.append(i)

list2 = []
list3 = list1.copy()
for i in range(len(list1)):
    list2.append(list1.pop())

if list2 == list3:
    print('Yes')
else:
    print('No')