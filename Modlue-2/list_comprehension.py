numbers = [1, 2, 3, 4, 5,6,7,8,9,10,15,35,95]
odd = []
for num in numbers:
    if num % 2 == 1 and num % 5 == 0:
        odd.append(num)
print(odd)
odd_nums = [num for num in numbers if num % 2 == 1]
print(odd_nums)

players = ['Virat', 'Rohit', 'AB', 'Gayle']
ages = [37, 38, 42, 45]
age_comb = []
for player in players:
    print('player:', player)
    for age in ages:
        print(player, age)
        age_comb.append([player, age])
print(age_comb)
age_comb2 = [[player, age] for player in players for age in ages]
print(age_comb2)