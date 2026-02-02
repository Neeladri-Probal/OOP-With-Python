nums = input().split()
x = int(nums[0])
y = int(nums[1])
flag = True
l = []
for i in range(x, y, 1):
    temp = i
    while(temp != 0):
        l.append(temp%10)
        temp = temp // 10
    for i in l:
        if(i == 4 or i == 7):
# for i in l:
#     if(i == 4 or i == 7):
print(l)