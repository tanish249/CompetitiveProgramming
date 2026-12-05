class Solution:
    def check_odd_pairs(self, A, B, C):
        num=[A,B,C]
        even=0
        odd=0
        for i in range(len(num)):
            if num[i]%2==0:
                even +=1
            else:
                odd +=1
        if even>=1 and odd>=1:
            return "YES"
        else:
            return "NO"
       