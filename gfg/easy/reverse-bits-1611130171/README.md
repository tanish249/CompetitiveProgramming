# Reverse Bits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Reverse the bits of a given non-negative integer  **n** and return the number obtained after reversal. No leading zeros are to be considered during reversal.
 
 **Examples:** 

```
Input: n = 11
Output: 13
Explanation: (11)10 = (1011)2, After reversing the bits we get: (1101)2 = (13)10.
```

```
Input: n = 10
Output: 5
Explanation: (10)10 = (1010)2, After reversing the bits we get: (0101)2 = (101)2 = (5)10.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T16:11:59.555Z  

```py
class Solution:
    def reverseBits(self,n):
        h=(bin(n)[2:])
        g=h[::-1]
        num=int(g,2)
        return num
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/reverse-bits-1611130171/1)