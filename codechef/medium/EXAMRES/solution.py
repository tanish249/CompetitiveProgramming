a,b,c=map(int,input().split())
h=a+b+c
if a>=35 and b>=35 and c>=35 and h>=120:
    print("PASS")
else:
    print("FAIL")