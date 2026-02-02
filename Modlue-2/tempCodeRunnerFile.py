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