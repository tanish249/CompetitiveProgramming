# Count 1's in binary array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a binary array  **arr[]**  that is sorted in non-increasing order, meaning all the 1's appear before the 0's. Find the total number of 1's present in the array.

 **Examples:** 

```
Input: arr[] = [1, 1, 1, 1, 1, 0, 0, 0]
Output: 5
Explanation: Count of 1's in the array is 5.

```

```
Input: arr[] = [1, 1, 1, 1, 1, 1, 1]
Output: 7
Explanation: Count of 1's in the array is 7.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T16:18:32.330Z  

```py
class Solution:
    def countOnes(self, arr):
        h=arr.count(1)
        return h
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/count-1s-in-binary-array-1587115620/1)