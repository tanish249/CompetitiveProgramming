t=int(input())
for i in range(t):
    a=int(input())
    nums=list(map(int,str(a)))
    if 7 in nums:
        print("YES")
    else:
        print("NO")