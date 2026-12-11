t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    h=int(b/a)
    if c>h:
        print(abs(c-h))
    else:
        print(0)