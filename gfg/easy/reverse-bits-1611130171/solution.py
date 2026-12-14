class Solution:
    def reverseBits(self,n):
        h=(bin(n)[2:])
        g=h[::-1]
        num=int(g,2)
        return num
        