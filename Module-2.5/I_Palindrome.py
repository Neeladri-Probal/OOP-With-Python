x = int(input())
z = x
y = 0
while(x != 0):
    i = x % 10
    y = y*10 + i
    x = x // 10
print(y)
if(z-y == 0):
    print("YES")
else:
    print("NO")
