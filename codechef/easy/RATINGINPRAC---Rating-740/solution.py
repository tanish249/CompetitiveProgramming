t=int(input())
for _  in range(t):
    a=int(input())
    nums=list(map(int,input().split()))
    arr=nums.copy()
    n=len(arr)
    for i in range(n):
        for j in range(n-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    if nums==arr:
        print("Yes")
    else:
        print("No")