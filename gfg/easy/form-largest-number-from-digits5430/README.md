# Largest from Digits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **arr[]** of numbers from  **0 to 9**. Rearrange elements of the array such that after combining all the elements of the array, the number formed is maximum.

Return the resulting number in the form of a string.

 **Examples:** 

```
Input: arr[] = [9, 0, 1, 3, 0]
Output: 93100
Explanation: Largest is 93100 which can be formed from array digits.
```

```
Input: arr[] = [1, 2, 3]
Output: 321
Explanation: Largest is 321 which can be formed from array digits.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T16:36:20.976Z  

```py
class Solution:
    def maxNumber(self, arr):
        arr.sort(reverse=True)
        h="".join(map(str,arr))
        return h
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/form-largest-number-from-digits5430/1)