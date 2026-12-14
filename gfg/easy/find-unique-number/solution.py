class Solution:
    def findUnique(self, arr):
        xor=0
        for i in range(len(arr)):
            xor=xor^arr[i]
        return xor