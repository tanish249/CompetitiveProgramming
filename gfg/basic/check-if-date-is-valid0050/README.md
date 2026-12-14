# Check if Date is Valid

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given three integers  **d**,  **m**, and  **y**  representing a date in the format  **dd/mm/yyyy**, determine whether the date is valid or not. 

A valid date must lie between 01/01/1800 and 31/12/9999 (inclusive) and satisfy the correct number of days for the given month and year.

 **Examples:** 

```
Input: d = 23, m = 8, y = 2003
Output: true
Explanation: The given date 23/8/2003 is valid.
```

```
Input: d = 30, m = 2, y = 1700
Output: false
Explanation: The given date 30/2/1700 is invalid.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T17:05:05.022Z  

```py
d = int(input())
m = int(input())
y = int(input())
if 1<=d<=31 and 1<=m<=12 and 1800<=y<=9999:
    print("true")
else:
    print("false")
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-if-date-is-valid0050/1)