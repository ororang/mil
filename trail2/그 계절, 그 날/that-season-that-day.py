Y, M, D = map(int, input().split())

days = [31,28,31,30,31,30,31,31,30,31,30,31]

season = {
    3: 'Spring', 4: 'Spring', 5: 'Spring',
    6: 'Summer', 7: 'Summer', 8: 'Summer',
    9: 'Fall', 10: 'Fall', 11: 'Fall',
    12: 'Winter', 1: 'Winter', 2: 'Winter',
}

if (Y % 4 == 0 and Y % 100 != 0) or Y % 400 == 0:
    days[1] = 29

if D > days[M-1]:
    print(-1)
else:
    print(season[M])