t=int(input())
for _ in range(t):
    a=input().lower()
    if a=="b":
        print("Battleship")
    elif a=="c":
        print("Cruiser")
    elif a=="d":
        print("Destroyer")
    elif a=="f":
        print("Frigate")