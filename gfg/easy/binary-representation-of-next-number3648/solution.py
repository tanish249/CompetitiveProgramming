class Solution:
    def binaryNextNumber(self, s: str) -> str:
        h=int(s,2)
        g=h+1
        num=(bin(g)[2:])
        return num
