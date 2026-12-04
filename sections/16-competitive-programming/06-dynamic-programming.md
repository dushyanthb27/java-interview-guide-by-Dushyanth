# Dynamic Programming Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Dynamic Programming Pattern](./README.md) > Question 6

---

## Pattern Overview

Dynamic Programming (DP) solves problems by breaking them into overlapping subproblems. Store solutions to avoid recomputation. **DP = Recursion + Memoization**.

## Mental Model

```
Problem has optimal substructure + overlapping subproblems

1. Recursion (top-down): f(n) = f(n-1) + f(n-2) + ... [naive]
2. Memoization (top-down): Store f(n) results in cache
3. Tabulation (bottom-up): Fill table from base cases up

Optimization = memoize OR build table
```

**Key Insight**: If you're computing the same thing repeatedly, cache it!

## When to Apply

| Problem Type | Pattern | Example |
|--------------|---------|---------|
| Optimal path/count | DP table | Climbing stairs, unique paths |
| 0/1 Knapsack | 2D DP | Subset sum, partition |
| Unbounded Knapsack | 1D DP | Coin change, rod cutting |
| Subsequence | 2D DP | LCS, Edit distance |
| String DP | 2D DP | Palindrome substrings |

## Short Snippets

### Top-Down (Memoization)
```java
Map<String, Integer> memo = new HashMap<>();

int dp(State state) {
    if (baseCase(state)) return baseCaseValue;
    
    String key = stateToKey(state);
    if (memo.containsKey(key)) return memo.get(key);
    
    int result = computeFromSubproblems(state);
    memo.put(key, result);
    return result;
}
```

### Bottom-Up (Tabulation)
```java
int[] dp = new int[n + 1];
dp[0] = baseCase0;
dp[1] = baseCase1;

for (int i = 2; i <= n; i++) {
    dp[i] = dp[i-1] + dp[i-2];  // recurrence relation
}
return dp[n];
```

### Fibonacci (Classic)
```java
// Top-down
int fib(int n, int[] memo) {
    if (n <= 1) return n;
    if (memo[n] != 0) return memo[n];
    return memo[n] = fib(n-1, memo) + fib(n-2, memo);
}

// Bottom-up
int fib(int n) {
    if (n <= 1) return n;
    int prev2 = 0, prev1 = 1;
    for (int i = 2; i <= n; i++) {
        int curr = prev1 + prev2;
        prev2 = prev1;
        prev1 = curr;
    }
    return prev1;
}
```

### 0/1 Knapsack
```java
int knapsack(int[] weights, int[] values, int capacity) {
    int n = weights.length;
    int[][] dp = new int[n+1][capacity+1];
    
    for (int i = 1; i <= n; i++) {
        for (int w = 0; w <= capacity; w++) {
            if (weights[i-1] <= w) {
                dp[i][w] = Math.max(
                    dp[i-1][w],  // don't take item
                    values[i-1] + dp[i-1][w - weights[i-1]]  // take item
                );
            } else {
                dp[i][w] = dp[i-1][w];
            }
        }
    }
    return dp[n][capacity];
}
```

### Longest Common Subsequence
```java
int lcs(String s1, String s2) {
    int m = s1.length(), n = s2.length();
    int[][] dp = new int[m+1][n+1];
    
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (s1.charAt(i-1) == s2.charAt(j-1)) {
                dp[i][j] = 1 + dp[i-1][j-1];
            } else {
                dp[i][j] = Math.max(dp[i-1][j], dp[i][j-1]);
            }
        }
    }
    return dp[m][n];
}
```

### Coin Change (Unbounded Knapsack)
```java
int coinChange(int[] coins, int amount) {
    int[] dp = new int[amount + 1];
    Arrays.fill(dp, amount + 1);
    dp[0] = 0;
    
    for (int i = 1; i <= amount; i++) {
        for (int coin : coins) {
            if (coin <= i) {
                dp[i] = Math.min(dp[i], 1 + dp[i - coin]);
            }
        }
    }
    return dp[amount] > amount ? -1 : dp[amount];
}
```

## Common DP Patterns

### Pattern 1: Linear DP
```
dp[i] depends on dp[i-1], dp[i-2], etc.
Examples: Fibonacci, climbing stairs, house robber
```

### Pattern 2: Grid DP
```
dp[i][j] depends on dp[i-1][j], dp[i][j-1], dp[i-1][j-1]
Examples: Unique paths, min path sum
```

### Pattern 3: Interval DP
```
dp[i][j] represents solution for subarray [i, j]
Examples: Longest palindromic substring, matrix chain multiplication
```

### Pattern 4: State Machine DP
```
dp[i][state] represents best solution at i with given state
Examples: Stock trading with cooldown
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | Very High | DP is central to Google's algorithmic interviews |
| **Meta** | High | Often combined with graphs |
| **Amazon** | High | Real-world optimization scenarios |
| **Microsoft** | High | Standard DP problems |
| **Apple** | Medium | Less emphasis on pure DP |
| **Netflix** | Medium | Optimization problems |

## Interview Tips

### Identifying DP Problems
1. **Overlapping subproblems**: Do you compute the same thing multiple times?
2. **Optimal substructure**: Can optimal solution be built from optimal sub-solutions?
3. **Keywords**: "maximize", "minimize", "count ways", "longest", "shortest"

### Solving Approach
1. **Define state**: What information do you need to track?
2. **Write recurrence**: How to compute dp[i] from smaller subproblems?
3. **Base cases**: What are the simplest cases?
4. **Compute order**: Bottom-up or top-down?
5. **Optimize space**: Can you reduce dimensions?

### Common Follow-ups
- "Can you optimize the space?" → often O(n²) → O(n)
- "Can you reconstruct the actual solution?" → store choices, backtrack
- "What if constraints are larger?" → consider greedy or approximation

---

**Difficulty**: 🟠 Senior  
**Google Frequency**: Very High  
**Last Updated**: 2026