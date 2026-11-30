t=int(input())
for _ in range(t):
    a=int(input())
    if 3>a:
        print("LIGHT")
    elif 3<=a<7:
        print("MODERATE")
    else:
        print("HEAVY")