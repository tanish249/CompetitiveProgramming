t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    if a==b:
        print("ANY")
    elif b>a:
        print("FIRST")
    else:
        print("SECOND")