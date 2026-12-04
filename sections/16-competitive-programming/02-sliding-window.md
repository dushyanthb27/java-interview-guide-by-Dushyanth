# Sliding Window Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Sliding Window Pattern](./README.md) > Question 2

---

## Pattern Overview

Sliding window maintains a "window" that slides across data to find optimal subarrays/substrings. Reduces O(n×k) to O(n) by reusing calculations.

## Mental Model

```
Array: [2, 1, 5, 1, 3, 2]  k=3

Window: [2,1,5] → sum=8
Slide:   [1,5,1] → sum=7 (reuse: 8-2+1=7)
Slide:    [5,1,3] → sum=9 (reuse: 7-1+3=9)
Slide:     [1,3,2] → sum=6 (reuse: 9-5+2=6)

Max = 9
```

**Key Insight**: When you need info about ALL contiguous subarrays of size k, or longest/shortest satisfying a condition.

## Two Types

### Fixed Size Window
```java
// Calculate first window, then slide
int windowSum = sum first k elements;
for (int i = k; i < n; i++) {
    windowSum += arr[i] - arr[i-k]; // slide
    max = Math.max(max, windowSum);
}
```

### Variable Size Window
```java
int left = 0;
for (int right = 0; right < n; right++) {
    expand window with arr[right];
    while (window violates condition) {
        shrink from left++;
    }
    // window [left, right] is valid
}
```

## When to Apply

| Problem Type | Window Type | Example |
|--------------|-------------|---------|
| Max sum of k consecutive | Fixed | "Maximum average of any subarray of size k" |
| Longest substring with condition | Variable | "Longest substring without repeating chars" |
| Minimum subarray ≥ target | Variable | "Shortest subarray with sum ≥ k" |
| Count anagrams | Fixed | "Find all anagram positions" |

## Short Snippets

### Max in Every Window (Deque)
```java
Deque<Integer> dq = new ArrayDeque<>(); // stores indices
for (int i = 0; i < n; i++) {
    // Remove out-of-window indices
    while (!dq.isEmpty() && dq.peek() < i - k + 1) dq.poll();
    // Remove smaller values (they'll never be max)
    while (!dq.isEmpty() && arr[dq.peekLast()] < arr[i]) dq.pollLast();
    dq.offer(i);
    if (i >= k-1) result.add(arr[dq.peek()]);
}
```

### Longest Substring Without Repeat
```java
Map<Character, Integer> seen = new HashMap<>();
int left = 0, maxLen = 0;
for (int right = 0; right < s.length(); right++) {
    char c = s.charAt(right);
    if (seen.containsKey(c) && seen.get(c) >= left) {
        left = seen.get(c) + 1; // shrink window
    }
    seen.put(c, right);
    maxLen = Math.max(maxLen, right - left + 1);
}
```

### Minimum Window Substring
```java
Map<Character, Integer> need = charCount(t);
Map<Character, Integer> window = new HashMap<>();
int formed = 0, required = need.size();

for (int r = 0, l = 0; r < s.length(); r++) {
    // expand
    window.put(c, window.getOrDefault(c,0)+1);
    if (need.containsKey(c) && window.get(c).equals(need.get(c))) formed++;

    // contract while valid
    while (formed == required) {
        // update answer
        if (r-l+1 < minLen) { minLen = r-l+1; answer = [l,r]; }
        // shrink from left
        char leftChar = s.charAt(l);
        window.put(leftChar, window.get(leftChar)-1);
        if (need.containsKey(leftChar) && window.get(leftChar) < need.get(leftChar)) formed--;
        l++;
    }
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | Very High | Loves variable-size windows, deque-based max/min |
| **Meta** | High | String problems in OAs |
| **Amazon** | High | Rate limiting, streaming scenarios |
| **Microsoft** | High | Fixed + variable types |
| **Netflix** | High | Streaming analytics |

## Interview Tips

- **Fixed window**: Sum first k, then slide by subtract-left-add-right
- **Variable window**: Expand → check validity → shrink while invalid
- **Deque trick**: For max in window, maintain decreasing order (front = max)
- **Follow-ups**: "Handle negatives?" → use prefix sums + hashmap instead

---

**Difficulty**: 🟡 Mid-Level  
**Google Frequency**: Very High  
**Last Updated**: 2026