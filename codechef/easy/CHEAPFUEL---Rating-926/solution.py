t=int(input())
for _ in range(t):
    a,b,c,d,e=map(int,input().split())
    P=a+c*e
    D=b+d*e
    if P==D:
        print("SAME PRICE")
    elif P>D:
        print('DIESEL')
    else:
        print("PETROL")