t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    n=a+b
    count=0
    for i in range(1,n+1):
        if n%i==0:
            count +=1
    if count==2:
        print("Alice")
    else:
        print("Bob")