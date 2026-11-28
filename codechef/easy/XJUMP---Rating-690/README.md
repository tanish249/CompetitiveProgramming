# XJUMP - Rating 690

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-28T18:53:17.932Z  

```py
t=int(input())
for _ in range(t):
    a,b,c,d=map(int,input().split())
    h=abs(a-c)
    g=abs(b-d)
    print(max(h,g))
```

---

[View on CodeChef](https://www.codechef.com/problems/XJUMP)