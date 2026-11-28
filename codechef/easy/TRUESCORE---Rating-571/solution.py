t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    if b>a:
        print("BIKE")
    elif a>b:
        print("CAR")
    else:
        print("SAME")