a, b = map(int, input().split())

count = 0
for i in range(a,b+1):
    if i > 9:
        c = str(i)
        ic = int(c[1])
        if i % 2 != 0 and ic != 5 and (i % 3 != 0 or i % 9 == 0):
            count += 1
    else:
        if i % 2 != 0 and i != 5 and (i % 3 != 0 or i % 9 == 0):
            count += 1
print(count)