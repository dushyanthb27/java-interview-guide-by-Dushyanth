# Monotonic Stack/Queue Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Monotonic Stack/Queue Pattern](./README.md) > Question 7

---

## Pattern Overview

Monotonic stack/queue maintains elements in monotonic (increasing/decreasing) order. Used for "next greater/smaller element" type problems in O(n) time.

## Mental Model

```
Array: [2, 1, 2, 4, 3]  Find next greater element for each

Stack (decreasing): 
Process 2: stack = [2]
Process 1: stack = [2, 1] (1 < 2, keep both)
Process 2: Pop 1 (found 2 as next greater for 1), stack = [2, 2]
Process 4: Pop both 2s (found 4), stack = [4]
Process 3: stack = [4, 3]

Result: [4, 2, 4, -1, -1]
```

**Key Insight**: Each element enters and leaves stack once → O(n) total.

## When to Apply

| Problem | Stack Type | Direction |
|---------|------------|-----------|
| Next greater element | Decreasing | Left to right |
| Previous smaller element | Increasing | Left to right |
| Largest rectangle in histogram | Increasing | Left to right |
| Trapping rainwater | Decreasing | Left to right |
| Sliding window max | Decreasing deque | Left to right |

## Short Snippets

### Next Greater Element
```java
int[] nextGreater(int[] nums) {
    int n = nums.length;
    int[] result = new int[n];
    Arrays.fill(result, -1);
    Stack<Integer> stack = new Stack<>();  // stores indices
    
    for (int i = 0; i < n; i++) {
        while (!stack.isEmpty() && nums[stack.peek()] < nums[i]) {
            result[stack.pop()] = nums[i];
        }
        stack.push(i);
    }
    return result;
}
```

### Largest Rectangle in Histogram
```java
int largestRectangle(int[] heights) {
    Stack<Integer> stack = new Stack<>();
    int maxArea = 0;
    
    for (int i = 0; i <= heights.length; i++) {
        int h = (i == heights.length) ? 0 : heights[i];
        
        while (!stack.isEmpty() && heights[stack.peek()] > h) {
            int height = heights[stack.pop()];
            int width = stack.isEmpty() ? i : i - stack.peek() - 1;
            maxArea = Math.max(maxArea, height * width);
        }
        stack.push(i);
    }
    return maxArea;
}
```

### Sliding Window Maximum (Monotonic Deque)
```java
int[] maxSlidingWindow(int[] nums, int k) {
    Deque<Integer> deque = new ArrayDeque<>();  // stores indices
    int[] result = new int[nums.length - k + 1];
    
    for (int i = 0; i < nums.length; i++) {
        // Remove out-of-window elements
        while (!deque.isEmpty() && deque.peekFirst() < i - k + 1) {
            deque.pollFirst();
        }
        
        // Remove smaller elements (they'll never be max)
        while (!deque.isEmpty() && nums[deque.peekLast()] < nums[i]) {
            deque.pollLast();
        }
        
        deque.offerLast(i);
        
        if (i >= k - 1) {
            result[i - k + 1] = nums[deque.peekFirst()];
        }
    }
    return result;
}
```

### Trapping Rain Water
```java
int trap(int[] height) {
    Stack<Integer> stack = new Stack<>();
    int water = 0;
    
    for (int i = 0; i < height.length; i++) {
        while (!stack.isEmpty() && height[stack.peek()] < height[i]) {
            int bottom = stack.pop();
            if (stack.isEmpty()) break;
            
            int distance = i - stack.peek() - 1;
            int boundedHeight = Math.min(height[i], height[stack.peek()]) - height[bottom];
            water += distance * boundedHeight;
        }
        stack.push(i);
    }
    return water;
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | High | Histogram and sliding window variations |
| **Meta** | Medium | Occasionally in harder rounds |
| **Amazon** | Medium | Real-world warehouse/inventory scenarios |
| **Microsoft** | Medium | Standard stack problems |
| **Apple** | Low | Rarely asks pure monotonic stack |

## Interview Tips

- **Store indices, not values**: Makes width calculation easier
- **Increasing vs Decreasing**: Increasing for "next smaller", decreasing for "next greater"
- **Sentinel value**: Add 0 or INF at end to flush remaining elements
- **Follow-ups**: "Can you do this without extra space?" → Usually no, O(n) space is optimal

---

**Difficulty**: 🟠 Senior  
**Google Frequency**: High  
**Last Updated**: 2026