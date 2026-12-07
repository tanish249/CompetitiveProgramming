t=int(input())
for _ in range(t):
    x,y=map(int,input().split())
    q1=x**4+4*y**2
    q2=4*y*x**2
    if q1==q2:
        print("YES")
    else:
        print("NO")