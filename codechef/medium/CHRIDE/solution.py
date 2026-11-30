a,b,c=map(int,input().split())
o=a*b
h=a-1
g=h*b
if a>=5 and c>=g:
    print("YES")
elif c>=o:
    print('YES')
else:
    print("NO")