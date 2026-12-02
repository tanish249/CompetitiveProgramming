t=int(input())
for _ in range(t):
    a=int(input())
    nums=list(map(int,str(a)))
    h=sum(nums)
    if h%10==0:
        print("Valid")
    else:
        print("Invalid")