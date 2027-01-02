a, b = map(int, input().split())


def has_369(n):
    s = str(abs(n))
    return "3" in s or "6" in s or "9" in s


def is_multiple_of_three(n):
    return n % 3 == 0


def checking(num1, num2):
    count = 0
    for i in range(num1, num2 + 1):
        if has_369(i) or is_multiple_of_three(i):
            count += 1
    print(count)


checking(a, b)