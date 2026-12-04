# Bit Manipulation Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Bit Manipulation Pattern](./README.md) > Question 13

---

## Pattern Overview

Bit manipulation uses bitwise operators to solve problems efficiently. Often reduces O(n) to O(1) or enables clever solutions.

## Mental Model

```
Common Operations:
- Check bit: (n & (1 << i)) != 0
- Set bit: n | (1 << i)
- Clear bit: n & ~(1 << i)
- Toggle bit: n ^ (1 << i)
- Check power of 2: (n & (n-1)) == 0
- Count set bits: Integer.bitCount(n)
- Rightmost set bit: n & -n
```

**Key Insight**: XOR is the star operator - x^x=0, x^0=x, associative.

## When to Apply

| Problem Type | Technique |
|--------------|-----------|
| Find single number | XOR all numbers |
| Find two unique numbers | XOR + partition by bit |
| Subset generation | Iterate through 2^n masks |
| Power of 2 check | n & (n-1) == 0 |
| Count set bits | Brian Kernighan's algorithm |

## Short Snippets

### Single Number (All Others Twice)
```java
int singleNumber(int[] nums) {
    int result = 0;
    for (int num : nums) {
        result ^= num;  // XOR cancels out pairs
    }
    return result;
}
```

### Two Single Numbers
```java
int[] twoSingleNumbers(int[] nums) {
    int xor = 0;
    for (int num : nums) xor ^= num;
    
    // Find rightmost set bit (where the two numbers differ)
    int rightmostBit = xor & -xor;
    
    int[] result = new int[2];
    for (int num : nums) {
        if ((num & rightmostBit) != 0) {
            result[0] ^= num;
        } else {
            result[1] ^= num;
        }
    }
    return result;
}
```

### Count Set Bits (Brian Kernighan)
```java
int countSetBits(int n) {
    int count = 0;
    while (n != 0) {
        n &= (n - 1);  // Clear rightmost set bit
        count++;
    }
    return count;
}
```

### Power of 2 Check
```java
boolean isPowerOfTwo(int n) {
    return n > 0 && (n & (n - 1)) == 0;
}
```

### Generate All Subsets
```java
List<List<Integer>> subsets(int[] nums) {
    List<List<Integer>> result = new ArrayList<>();
    int n = nums.length;
    
    for (int mask = 0; mask < (1 << n); mask++) {
        List<Integer> subset = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if ((mask & (1 << i)) != 0) {
                subset.add(nums[i]);
            }
        }
        result.add(subset);
    }
    return result;
}
```

### Reverse Bits
```java
int reverseBits(int n) {
    int result = 0;
    for (int i = 0; i < 32; i++) {
        result <<= 1;
        result |= (n & 1);
        n >>= 1;
    }
    return result;
}
```

### Maximum XOR of Two Numbers
```java
int findMaximumXOR(int[] nums) {
    int max = 0;
    int mask = 0;
    
    for (int i = 31; i >= 0; i--) {
        mask |= (1 << i);
        Set<Integer> prefixes = new HashSet<>();
        
        for (int num : nums) {
            prefixes.add(num & mask);
        }
        
        int candidate = max | (1 << i);
        for (int prefix : prefixes) {
            if (prefixes.contains(prefix ^ candidate)) {
                max = candidate;
                break;
            }
        }
    }
    return max;
}
```

### Add Two Numbers Without Arithmetic
```java
int add(int a, int b) {
    while (b != 0) {
        int carry = a & b;
        a = a ^ b;
        b = carry << 1;
    }
    return a;
}
```

## Common Bit Tricks

```java
// Get rightmost set bit
int rightmost = n & -n;

// Clear rightmost set bit
n = n & (n - 1);

// Check if odd
boolean isOdd = (n & 1) == 1;

// Swap two numbers
a ^= b;
b ^= a;
a ^= b;

// Find missing number (0 to n)
int missing = n;
for (int i = 0; i < nums.length; i++) {
    missing ^= i ^ nums[i];
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Google** | High | Efficiency and cleverness valued |
| **Meta** | High | Often combined with other patterns |
| **Amazon** | Medium | Occasionally in harder rounds |
| **Microsoft** | High | Standard bit manipulation problems |
| **Apple** | Medium | Low-level programming emphasis |
| **Netflix** | Medium | Performance optimization scenarios |

## Interview Tips

- **XOR properties**: Self-canceling, associative, commutative
- **Power of 2**: n & (n-1) == 0 is the classic trick
- **Mask patterns**: Learn to work with 1 << i masks
- **Follow-ups**: "Can you do this without arithmetic operators?" → Use bit manipulation

---

**Difficulty**: 🟡 Mid-Level  
**Google Frequency**: High  
**Last Updated**: 2026