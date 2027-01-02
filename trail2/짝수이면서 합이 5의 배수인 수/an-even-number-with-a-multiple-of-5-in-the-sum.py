n = int(input())

def five(num1):
    num2 = str(num1)
    a = str(num2[0])
    b = str(num2[1])
    if (int(a) + int(b)) % 5 == 0:
        return True


def yes(num):
    if num % 2 == 0 and five(num):
        return print('Yes')
    else:
        return print('No')
yes(n)