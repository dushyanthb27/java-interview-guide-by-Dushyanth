# Binary Search Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Binary Search Pattern](./README.md) > Question 3

---

## Pattern Overview

Binary search is O(log n) search in sorted data. But it's also a **pattern** - any problem where we can eliminate half the search space based on a condition.

## Mental Model

```
Condition: f(x) is FALSE for x < threshold, TRUE for x >= threshold

We want to find the threshold (first TRUE).

mid = lo + (hi-lo)/2;
if (f(mid)) hi = mid;      // mid could be answer, search left
else lo = mid + 1;         // mid too small, search right

Answer: lo (first TRUE)
```

**Key Insight**: Binary search isn't just for arrays - it's for finding thresholds in monotonic functions.

## Standard Template

```java
int binarySearch(int[] arr, int target) {
    int lo = 0, hi = arr.length - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] == target) return mid;
        else if (arr[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}
```

## When to Apply

| Problem Type | Approach | Example |
|--------------|----------|---------|
| Sorted array search | Standard | Find element in sorted array |
| Rotated array | Modified | Find min in rotated sorted array |
| Search space problems | Binary on answer | Koko eating bananas |
| First/Last occurrence | Slight tweak | First position of element |

## Short Snippets

### Find First Occurrence
```java
int findFirst(int[] arr, int target) {
    int lo = 0, hi = arr.length - 1;
    int result = -1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] >= target) {
            if (arr[mid] == target) result = mid;
            hi = mid - 1;  // keep searching left
        } else {
            lo = mid + 1;
        }
    }
    return result;
}
```

### Find Peak Element (Unsorted)
```java
int findPeak(int[] arr) {
    int lo = 0, hi = arr.length - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] < arr[mid + 1]) {
            lo = mid + 1;  // peak is to the right
        } else {
            hi = mid;  // peak is at mid or to the left
        }
    }
    return lo;
}
```

### Kth Smallest in Sorted Matrix
```java
int kthSmallest(int[][] matrix, int k) {
    int lo = matrix[0][0], hi = matrix[n-1][n-1];
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        int count = countLessOrEqual(matrix, mid);
        if (count < k) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}
```

### Find Minimum in Rotated Array
```java
int findMin(int[] nums) {
    int lo = 0, hi = nums.length - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] > nums[hi]) {
            lo = mid + 1;  // min is in right half
        } else {
            hi = mid;  // min is at mid or in left half
        }
    }
    return nums[lo];
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | Very High | Binary search is their #1 favorite pattern |
| **Microsoft** | Very High | Standard interview staple |
| **Amazon** | High | Often combined with other patterns |
| **Meta** | High | Many search-related problems |
| **Apple** | High | Clean implementations expected |

## Interview Tips

- **Off-by-one**: Use `lo < hi` vs `lo <= hi` carefully
- **Mid calculation**: `lo + (hi-lo)/2` prevents overflow
- **Check condition**: What does "valid" mean for your problem?
- **Follow-ups**: "Can you do this without binary search?" (usually O(n))

---

**Difficulty**: 🟡 Mid-Level  
**Google Frequency**: Very High  
**Last Updated**: 2026