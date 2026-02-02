numbers = [1, 2, 3, 4, 5,6,7,8,9,10]
numbers.append(99)
print(numbers)
numbers.insert(2,72)
print(numbers)
if 8 in numbers:
    numbers.remove(10)
print(numbers)
last = numbers.pop()    
print(last, numbers)
if 909 in numbers:
    index = numbers.index(909)
    print(index)
else:
    print('nai')
numbers.reverse()
print(numbers)
