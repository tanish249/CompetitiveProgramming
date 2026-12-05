t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    h=100-a
    g=200-b*2
    if g==h:
        print("BOTH")
    elif g>h:
        print("FIRST")
    else:
        print("SECOND")
