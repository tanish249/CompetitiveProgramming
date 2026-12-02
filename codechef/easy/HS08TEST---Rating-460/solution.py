a,b=map(float,input().split())
h=a+0.50
if b>=h and a%5==0:
    print(abs(h-b))
else:
    print(b)