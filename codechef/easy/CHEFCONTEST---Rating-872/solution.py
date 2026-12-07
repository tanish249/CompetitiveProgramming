t=int(input())
for _ in range(t):
    a,b,c,d=map(int,input().split())
    h=a+c*10
    g=b+d*10
    if h==g:
        print("Draw")
    elif h>g:
        print("Chefina")
    else:
        print("Chef")