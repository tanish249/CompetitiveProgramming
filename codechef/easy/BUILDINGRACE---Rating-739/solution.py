t=int(input())
for _ in range(t):
    a,b,c,d=map(int,input().split())
    h=a/c
    g=b/d
    if h==g:
        print("Both")
    elif g>h:
        print("Chef")
    else:
        print("Chefina")