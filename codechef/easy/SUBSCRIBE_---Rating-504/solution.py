import math 
t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    h=math.ceil(a/6)
    print(h*b)