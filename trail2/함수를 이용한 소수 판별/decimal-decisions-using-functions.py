a, b = map(int, input().split())


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def plus(num1, num2):
    total = 0
    for i in range(num1, num2 + 1):
        if is_prime(i):
            total += i
    print(total)


plus(a, b)