a, b = map(int, input().split())

def home(num1,num2):
    if num1 > num2:
        return num1 * 2, num2 + 10
    elif num1 == num2:
        return num1,num2
    else:
        return num1 + 10, num2 * 2

c = home(a,b)
print(c[0],c[1])