a=int(input())
nums=list(map(int,input().split()))
count=0
for i in range(len(nums)-1):
    if nums[i]%2!=0 and nums[i+1]%2==0:
        count +=1
print(count)
        