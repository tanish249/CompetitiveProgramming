# MINCOINS - Rating 712

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-28T18:42:34.403Z  

```py
import math
t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    h=math.ceil(b/100)
    if h>a:
        print(abs(a-h))
    else:
        print(0)
```

---

[View on CodeChef](https://www.codechef.com/problems/MINCOINS)