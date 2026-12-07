t=int(input())
for _ in range(t):
    a,b,c,d=map(int,input().split())
    h=c//a
    g=d//b
    if h==g:
        print(0)
    elif h>g:
        print(1)
    else:
        print(-1)