t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    if a>=b:
        print(b)
    else:
        h=b-a
        print(h*2+a)