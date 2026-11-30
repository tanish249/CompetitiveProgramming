import math 
t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    h=abs(a-b)
    g=math.ceil(h/c)
    print(g)