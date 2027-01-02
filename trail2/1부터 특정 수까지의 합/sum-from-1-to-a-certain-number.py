n = int(input())

def answer(num):
    total = 0
    for i in range(num+1):
        total += i
    return print(int(total/10))


answer(n)
