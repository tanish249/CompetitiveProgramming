n=int(input())
ans=[]
for i in range(1,n+1):
    if n%i==0:
        ans.append(i)
opp=[]
for i in range(len(ans)):
    if 10>=ans[i]:
        opp.append(ans[i])
print(max(opp))