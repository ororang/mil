a, b, c = map(int, input().split())

def small(num1, num2, num3):
    list1 = []
    list1.append(num1)
    list1.append(num2)
    list1.append(num3)
    return print(min(list1))

small(a,b,c)