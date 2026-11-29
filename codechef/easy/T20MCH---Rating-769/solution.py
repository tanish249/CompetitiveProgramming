a,b,c=map(int,input().split())
h=20-b
g=6*h*6
p=g+c
if p>a:
    print("YES")
else:
    print("NO")