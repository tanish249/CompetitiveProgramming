import math 
t=int(input())
for _ in range(t):
    a=int(input())
    if a==2:
        print(2)
    else:
        print(math.factorial(a))