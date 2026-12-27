list1 = list(map(int,input().split()))

odd_total = 0
even_total = 0

for i in range(len(list1)):
    if i % 2 == 0:
        odd_total += list1[i]
    else:
        even_total += list1[i]
if even_total > odd_total:
    print(even_total-odd_total)
else:
    print(odd_total-even_total)