n = int(input())
l = []
numbers = input().split()
for num in numbers:
    l.append(int(num))
mx_idx = l.index(max(l))
mn_idx = l.index(min(l))
mx = max(l)
mn = min(l)
l[mx_idx] = mn
l[mn_idx] = mx
for i in l:
    print(i,end=" ")