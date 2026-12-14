a=int(input())
b=input()
log=list(b)
count=0
num=['a',"u","e","o","i"]
for i in range(len(log)):
    if log[i] in num:
        count +=1
print(count)