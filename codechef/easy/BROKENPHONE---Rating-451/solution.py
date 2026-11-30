t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    if a==b:
        print("ANY")
    elif b>a:
        print("REPAIR")
    else:
        print("NEW PHONE")