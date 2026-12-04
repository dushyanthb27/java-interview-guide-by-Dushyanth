# Segment Tree & Fenwick Tree Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Segment Tree & Fenwick Tree Pattern](./README.md) > Question 12

---

## Pattern Overview

Advanced data structures for range queries (sum, min, max) and point/range updates in O(log n) time.

## Mental Model

```
Range Sum Query:
- Array: [1, 3, 5, 7, 9, 11]
- Query(1, 3) = sum(3, 5, 7) = 15

Naive: O(n) per query
Prefix Sum: O(1) query, O(n) update
Fenwick Tree (BIT): O(log n) query, O(log n) update
Segment Tree: O(log n) query, O(log n) update (supports range updates)
```

**Key Insight**: Fenwick tree is simpler and great for prefix sums. Segment tree handles complex range queries (min, max, gcd).

## When to Apply

| Structure | Use Case |
|-----------|----------|
| Fenwick Tree (BIT) | Range sum queries with point updates |
| Segment Tree | Range min/max/sum with point or range updates |
| Count of Smaller Numbers | Inversion count, range queries |

## Short Snippets

### Fenwick Tree (Binary Indexed Tree)
```java
class FenwickTree {
    int[] tree;
    int n;
    
    FenwickTree(int n) {
        this.n = n;
        this.tree = new int[n + 1];
    }
    
    void update(int i, int delta) {
        for (++i; i <= n; i += i & -i) {
            tree[i] += delta;
        }
    }
    
    int query(int i) {
        int sum = 0;
        for (++i; i > 0; i -= i & -i) {
            sum += tree[i];
        }
        return sum;
    }
    
    int rangeQuery(int left, int right) {
        return query(right) - query(left - 1);
    }
}
```

### Segment Tree
```java
class SegmentTree {
    int[] tree;
    int n;
    
    SegmentTree(int[] arr) {
        n = arr.length;
        tree = new int[4 * n];
        build(arr, 0, 0, n - 1);
    }
    
    void build(int[] arr, int node, int start, int end) {
        if (start == end) {
            tree[node] = arr[start];
            return;
        }
        int mid = (start + end) / 2;
        build(arr, 2 * node + 1, start, mid);
        build(arr, 2 * node + 2, mid + 1, end);
        tree[node] = tree[2 * node + 1] + tree[2 * node + 2];
    }
    
    int query(int node, int start, int end, int l, int r) {
        if (r < start || end < l) return 0;
        if (l <= start && end <= r) return tree[node];
        
        int mid = (start + end) / 2;
        return query(2 * node + 1, start, mid, l, r) + 
               query(2 * node + 2, mid + 1, end, l, r);
    }
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | Medium | Advanced algorithmic interviews |
| **Meta** | Low | Rarely asked in standard rounds |
| **Amazon** | Low | Rarely asked |
| **Microsoft** | Medium | Sometimes in senior rounds |
| **Apple** | Low | Rarely asked |

## Interview Tips

- **Fenwick tree** is much easier to implement in interviews than Segment tree
- **Clarify update frequency**: If updates are rare, prefix sums might be better
- **Follow-ups**: "Can you do lazy propagation?" (for range updates in segment tree)

---

**Difficulty**: 🔴 Staff/Principal  
**Google Frequency**: Medium  
**Last Updated**: 2026