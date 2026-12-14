class Solution:
    def isBinaryPalindrome(self, n):
        h=(bin(n)[2:])
        g=h[::-1]
        if h==g:
            return True
        else:
            return False