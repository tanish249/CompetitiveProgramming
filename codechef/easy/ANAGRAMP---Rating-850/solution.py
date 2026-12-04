t=int(input())
for _ in range(t):
    a=input()
    b=input()
    num1=list(sorted(a))
    num2=list(sorted(b))
    if num1==num2:
        print("YES")
    else:
        print("NO")