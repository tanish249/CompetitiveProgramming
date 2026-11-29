t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    if a==b or a==0 or b==0:
        print(0)
    else:
        print(min(a,b))