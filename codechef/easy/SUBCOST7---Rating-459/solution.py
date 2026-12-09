t=int(input())
for _ in range(t):
    a,b,c,=map(int,input().split())
    if a>3:
        h=abs(3-a)
        g=3*b
        f=h*c
        print(g+f)
    else:
        print(a*b)