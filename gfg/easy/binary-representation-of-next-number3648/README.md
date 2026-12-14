# Binary Representation of Next

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a binary representation in the form of a string  **s**  of a number n, find the binary representation of n + 1.

 **Note:**  The resulting binary string should not contain leading zeros.

 **Examples:** 

```
Input: s = "10"
Output: 11
Explanation: "10" is the binary representation of 2 and binary representation of 3 is "11"
```

```
Input: s = "111"
Output: 1000
Explanation: "111" is the binary representation of 7 and binary representation of 8 is "1000"
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T16:09:26.845Z  

```py
class Solution:
    def binaryNextNumber(self, s: str) -> str:
        h=int(s,2)
        g=h+1
        num=(bin(g)[2:])
        return num

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/binary-representation-of-next-number3648/1)