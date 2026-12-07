t=int(input())
for _ in range(t):
    a=int(input())
    h=int((bin(a)[2:]))
    num=list(map(int,str(h)))
    g=sum(num)
    if g%2==0:
        print("EVEN")
    else:
        print("ODD")
 