# Two Pointers Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Two Pointers Pattern](./README.md) > Question 1

---

## Pattern Overview

Two pointers uses two indices (pointers) traversing an array/list to solve problems in O(n) instead of O(n²). Pointers move based on comparison results.

## Mental Model

```
Array: [1, 2, 3, 4, 5, 6, 7, 8, 9]  Target: 10

Step 1: left=0(1), right=8(9) → 1+9=10 ✓ Found!

OR iterate through: while left < right
  - sum too small? → left++ (need bigger)
  - sum too big?   → right-- (need smaller)
```

**Key Insight**: Use when sorted array + need to find pairs/triplets that satisfy a condition.

## When to Apply

| Scenario | Movement | Example Problems |
|----------|----------|------------------|
| Sorted array + target sum | ← → (towards center) | Two Sum, 3Sum |
| Linked list cycle | fast/slow (different speeds) | Detect cycle, find middle |
| Palindrome | ← → (towards center) | Valid palindrome |
| Partitioning | ← → (partitioning) | Dutch national flag |
| Merge sorted | Both → (synchronous) | Merge two arrays |

## Short Snippets

### Basic Two Sum (Sorted)
```java
int left = 0, right = nums.length - 1;
while (left < right) {
    int sum = nums[left] + nums[right];
    if (sum == target) return new int[]{left, right};
    else if (sum < target) left++;
    else right--;
}
```

### Find Middle (Linked List)
```java
ListNode slow = head, fast = head;
while (fast != null && fast.next != null) {
    slow = slow.next;
    fast = fast.next.next;
}
return slow; // middle node
```

### Detect Cycle
```java
ListNode slow = head, fast = head;
while (fast != null && fast.next != null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow == fast) return true; // cycle exists
}
return false;
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | Very High | Loves sum variants (2Sum, 3Sum, 4Sum), sorted array problems |
| **Meta** | High | Palindrome and string problems in screens |
| **Amazon** | High | Common in OA and phone interviews |
| **Microsoft** | High | Standard array/string problems |
| **Apple** | High | Clean implementations expected |

## Interview Tips

- **Clarify first**: Is the array sorted? Can there be duplicates?
- **Edge cases**: Empty array, single element, no valid pair
- **Follow-ups**: "How would you handle duplicates?" → skip duplicates after finding a match

---

**Difficulty**: 🟡 Mid-Level  
**Google Frequency**: Very High  
**Last Updated**: 2026