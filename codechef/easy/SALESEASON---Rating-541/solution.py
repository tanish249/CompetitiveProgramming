t=int(input())
for _ in range(t):
    a=int(input())
    if 100<a<=1000:
        print(a-25)
    elif 1000<a<=5000:
        print(a-100)
    elif a>5000:
        print(a-500)
    else:
        print(a)