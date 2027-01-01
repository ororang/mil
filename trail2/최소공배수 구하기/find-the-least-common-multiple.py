n, m = map(int, input().split())

list1 = []

for i in range(1,n+1):
    if m % i == 0 and n % i == 0:
        list1.append(i)

print(round(m*n/max(list1)))