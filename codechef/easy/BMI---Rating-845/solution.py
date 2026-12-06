t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    h=b**2
    g=a//h
    if 18>=g:
        print(1)
    elif 19<=g<=24:
        print(2)
    elif 25<=g<=29:
        print(3)
    else:
        print(4)