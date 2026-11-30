import math 

a=input()
num1=list(a)
num2=["A","E","I","O","U"]
ans=[]
for i in range(len(num1)):
    if num1[i] not in num2:
        ans.append(num1[i])
h=len(ans)
g=math.factorial(h)
print(g)