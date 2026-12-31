n = 5

for _ in range(n):
    arr = list(input().split())
    arr = [_.upper() for _ in arr]
    for __ in arr:
        print(__, end=" ")
    print()
