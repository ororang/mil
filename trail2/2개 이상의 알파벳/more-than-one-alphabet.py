A = input()

def diff(str1):
    count = 0
    set1 = set(A)
    if len(set1) >= 2:
        print('Yes')
    else:
        print('No')

diff(A)