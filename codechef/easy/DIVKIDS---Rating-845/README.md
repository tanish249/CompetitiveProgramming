# DIVKIDS - Rating 845

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### DIividing Candies

Chef has gone to the candy store, to buy a jar of candies for his kids. There are $N$ jars, the $i$-th jar having $A_i$ candies.

Chef has $X$ children, and therefore he requires that whichever jar he chooses must have candies evenly divisible among all his $X$ children, so that there is no fighting.

Among all such jars, Chef will choose the largest jar (i.e. the one with the most candies). Find the number of candies in the jar Chef chose. In case Chef will not choose a jar at all, output $0$.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of multiple lines of input. The first line contains $2$ integers $N$ and $X$. The second line contains $N$ integers - $A_1, A_2, \ldots, A_N$.
### Output Format

For each test case, output on a new line the number of candies in the jar Chef chose, or $0$ if he chose none.

### Constraints
- $1 \le T \le 100$
- $1 \le N \le 100$
- $1 \le X \le 5$
- $1 \le A_i \le 100$
### Sample 1:
Input
Output

```
4
4 1
2 3 5 7
4 3
2 3 5 7
4 3
3 9 11 6
4 4
3 9 11 6

```

```
7
3
9
0
```

### Explanation:

 **Test Case 1** : Chef can buy any jar since all are evenly divisible among $1$ child. Out of all the options, he chooses the largest jar with $7$ candies.

 **Test Case 2**  : Only the jar with $3$ candies is evenly divisible among Chef's $3$ children.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-08T15:47:14.008Z  

```py
t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    nums=list(map(int,input().split()))
    ans=[]
    for i in range(len(nums)):
        if nums[i]%b==0:
            ans.append(nums[i])
    if len(ans)==0:
        print(0)
    else:
        print(max(ans))
            
```

---

[View on CodeChef](https://www.codechef.com/problems/DIVKIDS)