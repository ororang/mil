y = int(input())

def yoon(num1):
    if (num1 % 4 == 0 and num1 % 100 != 0) or num1 % 400 == 0:
        return print('true')
    else:
        return print('false')
    
yoon(y)