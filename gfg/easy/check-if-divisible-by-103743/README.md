# Check Binary Divisible by 10

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a binary string  **s**, return  **true** if its decimal representation is divisible by  **10**, otherwise return  **false**.

 **Examples:** 

```
Input: s = "1010"
Output: true
Explanation: The decimal value of "1010" is 10, which is divisible by 10.
```

```
Input: s = "10"
Output: false
Explanation: The decimal value of "10" is 2, which is not divisible by 10.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T14:32:54.307Z  

```py
class Solution:
    def isDivisible(self, s):
        h=int(s,2)
        if h%10==0:
            return True
        else:
            return False
      
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-if-divisible-by-103743/1)