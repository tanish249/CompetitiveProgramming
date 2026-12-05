class Solution:
    def intersect(self, nums1, nums2):
        ans=[]
        for i in nums1:
            if i in nums2:
                ans.append(i)
        ans.sort()
        return ans
        