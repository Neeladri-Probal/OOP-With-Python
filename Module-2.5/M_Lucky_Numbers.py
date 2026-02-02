nums = input().split()
x = int(nums[0])
y = int(nums[1])
flag = True
l = []
bflag = True
for i in range(x, y+1, 1):
    temp = i
    while(temp != 0):
        l.append(temp%10)
        temp = temp // 10
    flag = True
    for j in l:
        if(j == 4 or j == 7):
            flag = True
        else:
            flag = False
            break
    if flag == True:
        print(i, end=" ")
        bflag = False
    l.clear()
if(bflag == True):
    print(-1)

