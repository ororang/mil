a, b = map(int, input().split())

def is_prime(n):
    for i in range(2,n):
        if n% i == 0:
            return False
    return True


def c(num1,num2):
    if num1==num2+1:
        return 0
    else:
        return c(num1+1,num2) + int((num1//10+num1%10)%2==0 and is_prime(num1))

print(c(a,b))
