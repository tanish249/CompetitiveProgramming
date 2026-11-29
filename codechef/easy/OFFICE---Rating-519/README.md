# OFFICE - Rating 519

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T11:10:25.613Z  

```py
t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    h=a*b
    g=h//2
    if c>g:
        print("YES")
    else:
        print("NO")
```

---

[View on CodeChef](https://www.codechef.com/problems/OFFICE)