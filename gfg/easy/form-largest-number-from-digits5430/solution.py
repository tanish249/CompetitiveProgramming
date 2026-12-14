class Solution:
    def maxNumber(self, arr):
        arr.sort(reverse=True)
        h="".join(map(str,arr))
        return h