t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    e,f,g=map(int,input().split())
    o=a+b+c
    p=e+f+g
    if o>p:
        print("Dragon")
    elif p>o:
        print("Sloth")
    elif o==p and a>e:
        print("Dragon")
    elif o==p and e>a:
        print("Sloth")
    elif o==p and a==e and b>f:
        print("Dragon")
    elif o==p and a==e and f>b:
        print("Sloth")
    else:
        print("TIE")