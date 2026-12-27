from itertools import count
list1 = list(map(int,input().split()))

even_total = 0
odd_total = 0
odd_avg = 0
for i in range(0,len(list1)):
    if i %2 != 0:
        even_total += list1[i]
for i in range(2,len(list1),3):
        odd_total += list1[i]
        odd_avg += 1
print(f'{even_total} {odd_total/odd_avg:.1f}')

