n, m = map(int, input().split())

def swap(num1,num2):
    num1,num2 = num2,num1
    return print(num1, num2)

swap(n,m)