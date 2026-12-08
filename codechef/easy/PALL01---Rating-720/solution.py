t=int(input())
for _ in range(t):
    a=input()
    h=a[::-1]
    if a==h:
        print("wins")
    else:
        print("loses")