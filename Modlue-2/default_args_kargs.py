def sum(num1, num2, num3 = 0):
    return (num1 + num2 + num3)
print(sum(10,20))

def all_sum(num1, num2, *numbers):
    print(numbers)
    sum = 0 
    for num in numbers:
        print(num)
        sum = sum + num
    return sum
total = all_sum(10,20,30,40,50)
print(total)