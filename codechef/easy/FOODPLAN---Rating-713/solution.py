t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    h=a/10
    g=a-h
    if g>b:
        print("DINING")
    elif g==b:
        print("EITHER")
    else:
        print("ONLINE")