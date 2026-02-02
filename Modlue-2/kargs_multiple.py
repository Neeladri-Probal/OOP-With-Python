def full_name(first, last, **addition):
    name = f'{first} {last}'
    # print(addition)
    # print(addition['g'])
    for key, value in addition.items():
        print(key, value)
    return name
# name = full_name('alu','kodu')
name = full_name(last='kodu',first='alu',f='hello', g='world')
print(name)

def a_lot(num1, num2):
    sum = num1 + num2
    deduct = num1 - num2
    mult = num1*num2
    return sum, deduct, mult
calc = a_lot(10,20)
print(calc)