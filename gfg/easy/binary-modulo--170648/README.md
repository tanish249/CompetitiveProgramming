# Binary Modulo

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a binary string  **s**  and an integer  **m**. The string  **s**  represents a binary number. Consider decimal equivalent  **k** of s, and return the value of  **k % m**, where % denotes the modulo (mod) operation.

 **Examples:** 

```
Input: s = "101", m = 2
Output: 1
Explanation: The binary string "101" corresponds to the decimal number 5. So, k = 5. When we compute k%m = 5%2, we get 1. Therefore answer for this test case is 1.
```

```
Input: s = "1000", m = 4
Output: 0
Explanation: The binary string "1000" corresponds to the decimal number 8. So, k = 8. When we compute k%m = 8%2, we get 0. Therefore answer for this test case is 0.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T14:33:47.484Z  

```py
class Solution:
    def modulo(self, s, m):
        h=int(s,2)
        return h%m
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/binary-modulo--170648/1)