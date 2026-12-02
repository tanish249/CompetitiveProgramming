t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    h=500-a*2
    g=1000-(a+b)*4
    o=h+g
    n=1000-b*4
    m=500-(a+b)*2
    p=m+n
    print(max(o,p))