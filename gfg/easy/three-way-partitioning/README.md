# Three Way Partitioning

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **arr[]**  and a range  **a**,  **b**. The task is to partition the array around the range such that the array is divided into three parts.

- All elements smaller than a come first.
- All elements in range a to b come next.
- All elements greater than b appear in the end.

The individual elements of three sets can appear in any order. You are required to return the modified array.

 **Note** : The generated output is true if you modify the given array successfully. Otherwise false.

 **Examples:** 

```
Input: arr[] = [1, 2, 3, 3, 4], a = 1, b = 2
Output: true
Explanation: One possible arrangement is: {1, 2, 3, 3, 4}. If you return a valid arrangement, output will be true.

```

```
Input: arr[] = [1, 4, 3, 6, 2, 1], a = 1, b = 3
Output: true
Explanation: One possible arrangement is: {1, 3, 2, 1, 4, 6}. If you return a valid arrangement, output will be true.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T16:22:32.634Z  

```py
class Solution:
    def threeWayPartition(self, arr: list[int], a: int, b: int) -> None:
        ans1 = []
        ans2 = []
        ans3 = []

        for i in range(len(arr)):
            if arr[i] < a:
                ans1.append(arr[i])
            elif a <= arr[i] and arr[i] <= b:
                ans2.append(arr[i])
            elif arr[i] > b:
                ans3.append(arr[i])

        arr[:] = ans1 + ans2 + ans3
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/three-way-partitioning/1)