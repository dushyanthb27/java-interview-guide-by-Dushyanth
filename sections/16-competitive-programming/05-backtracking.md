# Backtracking Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Backtracking Pattern](./README.md) > Question 5

---

## Pattern Overview

Backtracking explores all possible solutions by making choices and undoing them ("backtracking") when a path fails. It's DFS over the solution space.

## Mental Model

```
backtrack(state, choices):
    if isSolution(state): record solution
    for choice in choices:
        if isValid(choice):
            make choice
            backtrack(state', choices')
            undo choice  ← backtracking step
```

**Key Insight**: The "undo" step is what makes it backtracking instead of brute force.

## When to Apply

| Problem Type | Pattern |
|--------------|---------|
| Generate all permutations | Try each element, mark used, unmark |
| Generate all combinations | Try each element, recurse on remaining |
| Generate all subsets | Include/exclude each element |
| Sudoku/N-Queens | Place, check, backtrack if invalid |

## Short Snippets

### Permutations
```java
void backtrack(int[] nums, List<Integer> path, boolean[] used, List<List<Integer>> result) {
    if (path.size() == nums.length) {
        result.add(new ArrayList<>(path));
        return;
    }
    
    for (int i = 0; i < nums.length; i++) {
        if (used[i]) continue;  // skip already used
        
        path.add(nums[i]);
        used[i] = true;
        backtrack(nums, path, used, result);
        used[i] = false;  // backtrack
        path.remove(path.size() - 1);
    }
}
```

### Combinations (k from n)
```java
void combine(int start, int k, List<Integer> path, List<List<Integer>> result) {
    if (k == 0) {
        result.add(new ArrayList<>(path));
        return;
    }
    
    for (int i = start; i <= n - k + 1; i++) {
        path.add(i);
        combine(i + 1, k - 1, path, result);
        path.remove(path.size() - 1);  // backtrack
    }
}
```

### Subsets
```java
void subsets(int[] nums, int start, List<Integer> path, List<List<Integer>> result) {
    result.add(new ArrayList<>(path));  // include current state
    
    for (int i = start; i < nums.length; i++) {
        path.add(nums[i]);
        subsets(nums, i + 1, path, result);
        path.remove(path.size() - 1);  // backtrack
    }
}
```

### N-Queens
```java
void solve(char[][] board, int row) {
    if (row == n) {
        recordSolution(board);
        return;
    }
    
    for (int col = 0; col < n; col++) {
        if (isValid(board, row, col)) {
            board[row][col] = 'Q';  // make choice
            solve(board, row + 1);
            board[row][col] = '.';  // backtrack
        }
    }
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | High | Permutations, combinations, and puzzles |
| **Meta** | Medium | More graph-heavy than backtracking |
| **Amazon** | Medium | Less emphasis on pure backtracking |
| **Microsoft** | Medium | Some combinatorial problems |
| **Apple** | Low | Rarely asks pure backtracking |

## Interview Tips

- **Pruning**: Cut branches early when you know they won't lead to valid solutions
- **State management**: Be careful about mutating shared state
- **Follow-ups**: "Can you optimize this?" → memoization or iterative generation

---

**Difficulty**: 🟠 Senior  
**Google Frequency**: High  
**Last Updated**: 2026