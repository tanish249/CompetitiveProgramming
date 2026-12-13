t=int(input())
for _ in range(t):
    a=int(input())
    b=input()
    num=list(b)
    ans=[]
    for i in range(len(num)):
        if num[i]=="A":
            ans.append("T")
        elif num[i]=="T":
            ans.append("A")
        elif num[i]=="C":
            ans.append("G")
        elif num[i]=="G":
            ans.append("C")
    p="".join(ans)
    print(p)