a,b,c=map(int,input().split())
h=c*b
if h==a:
    print("EQUAL")
elif a>h:
    print("B")
else:
    print('A')