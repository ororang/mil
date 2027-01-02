M, D = map(int, input().split())
# 4 6 9 11 30 나머지는 31 2월 28
list1 = [31,28,31,30,31,30,31,31,30,31,30,31]

if M >12:
    print('No')
else:
    if D > list1[M-1]:
        print('No')
    else:
        print('Yes')
