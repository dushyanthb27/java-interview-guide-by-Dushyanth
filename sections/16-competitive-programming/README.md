# Competitive Programming & Algorithm Patterns for Big Tech Interviews

[Home](../../README.md) > Competitive Programming & Algorithm Patterns

---

## Overview

This section covers essential algorithmic patterns commonly tested in technical interviews at top technology companies including Google, Meta, Amazon, Microsoft, Apple, and Netflix. Understanding these patterns is crucial for solving interview problems efficiently and demonstrating algorithmic thinking skills that big tech companies value.

The patterns in this section are organized by frequency of appearance in interviews, with Google's specific preferences highlighted throughout. Each pattern includes comprehensive explanations, Java implementations, complexity analysis, and real-world production applications.

## Prerequisites

- [Java Fundamentals](../01-java-fundamentals/README.md) - Understanding of data types, arrays, and control flow
- [OOP Concepts](../02-oop-concepts/README.md) - Object-oriented programming principles
- [Collections Framework](../03-collections-framework/README.md) - ArrayList, HashMap, HashSet, LinkedList
- [Java 8+ Features](../06-java8-plus-features/README.md) - Lambdas, streams, and functional programming
- [Performance Optimization](../12-performance-optimization/README.md) - Big O notation and algorithm analysis

## Pattern Frequency Heatmap

The following heatmap shows how frequently each pattern appears in interviews at major tech companies:

| Pattern | Google | Meta | Amazon | Microsoft | Netflix | Apple |
|---------|--------|------|--------|-----------|---------|-------|
| Two Pointers | Very High | High | High | High | Medium | High |
| Sliding Window | Very High | High | High | High | High | High |
| Binary Search | Very High | High | High | Very High | Medium | High |
| BFS/DFS | High | Very High | High | High | Medium | High |
| Backtracking | High | High | Medium | Medium | Low | Medium |
| Dynamic Programming | Very High | High | High | High | Medium | High |
| Monotonic Stack | High | Medium | Medium | Medium | Low | Medium |
| Union-Find | Medium | High | Medium | Medium | Low | Medium |
| Topological Sort | Medium | High | Medium | Medium | Medium | Medium |
| Trie | High | Medium | Medium | Medium | Low | Medium |
| Graph Algorithms | High | Very High | High | High | Medium | High |
| Segment Tree | Medium | Low | Low | Medium | Low | Low |
| Fenwick Tree | Medium | Low | Low | Medium | Low | Low |
| Bit Manipulation | High | High | Medium | High | Medium | High |

### Frequency Legend

- **Very High**: Appears in 60-80%+ of interviews for this company
- **High**: Appears in 40-60% of interviews
- **Medium**: Appears in 20-40% of interviews
- **Low**: Appears in less than 20% of interviews

## Why These Patterns Matter for Big Tech

### Google
Google interviews are notorious for testing binary search variants, sliding window problems, and dynamic programming with heavy optimization requirements. Google engineers expect candidates to recognize patterns quickly and discuss time/space tradeoffs in depth.

### Meta
Meta (Facebook) places significant emphasis on graph algorithms, BFS/DFS traversals, and problems that require optimizing for both time and space. Meta's interviews often include system design integrated with algorithmic problems.

### Amazon
Amazon interviews combine algorithmic problems with system design thinking. They often present real-world scenarios requiring candidates to choose appropriate data structures and algorithms while discussing scalability.

### Microsoft
Microsoft interviews traditionally focus on tree traversals, binary search variants, and problems that can be solved through multiple approaches. They value clear explanations of the thought process.

### Netflix
Netflix focuses on problems related to streaming, recommendation systems, and performance optimization. Understanding time complexity is crucial for Netflix interviews.

### Apple
Apple interviews emphasize clean, efficient code with minimal edge cases. They prefer solutions that are both optimal and maintainable.

## Question Index

| # | Pattern | Difficulty | File | Google Frequency |
|---|---------|------------|------|------------------|
| 1 | Two Pointers Pattern | 🟡 | [01-two-pointers.md](./01-two-pointers.md) | Very High |
| 2 | Sliding Window Pattern | 🟡 | [02-sliding-window.md](./02-sliding-window.md) | Very High |
| 3 | Binary Search Pattern | 🟡 | [03-binary-search.md](./03-binary-search.md) | Very High |
| 4 | BFS/DFS Pattern | 🟡 | [04-bfs-dfs-patterns.md](./04-bfs-dfs-patterns.md) | High |
| 5 | Backtracking Pattern | 🟠 | [05-backtracking.md](./05-backtracking.md) | High |
| 6 | Dynamic Programming | 🟠 | [06-dynamic-programming.md](./06-dynamic-programming.md) | Very High |
| 7 | Monotonic Stack/Queue | 🟠 | [07-monotonic-stack-queue.md](./07-monotonic-stack-queue.md) | High |
| 8 | Union-Find (Disjoint Set) | 🟠 | [08-union-find.md](./08-union-find.md) | Medium |
| 9 | Topological Sort | 🟠 | [09-topological-sort.md](./09-topological-sort.md) | Medium |
| 10 | Trie (Prefix Tree) | 🟠 | [10-trie.md](./10-trie.md) | High |
| 11 | Graph Algorithms | 🟠 | [11-graph-algorithms.md](./11-graph-algorithms.md) | High |
| 12 | Segment Tree & Fenwick Tree | 🔴 | [12-segment-fenwick-tree.md](./12-segment-fenwick-tree.md) | Medium |
| 13 | Bit Manipulation | 🟡 | [13-bit-manipulation.md](./13-bit-manipulation.md) | High |

## Problem-Solving Framework

When approaching algorithmic problems in interviews, follow this systematic framework:

### 1. Clarify the Problem
- What are the input constraints? (n up to 10^5, values up to 10^9, etc.)
- Are there any edge cases? (empty input, single element, duplicates)
- What is the expected output format?
- Are there multiple valid solutions, or is there a specific answer expected?

### 2. Identify the Pattern
- Does the problem involve searching in sorted data? → Binary Search
- Do you need to track a range or window? → Sliding Window
- Is there a relationship between elements? → Graph/Tree patterns
- Does the problem have overlapping subproblems? → Dynamic Programming
- Do you need to explore all possible combinations? → Backtracking

### 3. Design the Approach
- Choose the appropriate pattern
- Define the algorithm steps
- Consider edge cases and how to handle them
- Plan the data structures you'll need

### 4. Analyze Complexity
- Time complexity (best, average, worst cases)
- Space complexity (auxiliary vs. total)
- Can you optimize further?

### 5. Implement
- Write clean, readable Java code
- Use meaningful variable names
- Add comments for complex logic
- Handle edge cases explicitly

### 6. Test and Optimize
- Test with sample inputs
- Test edge cases
- Look for optimization opportunities
- Discuss follow-up questions

## Key Takeaways

- **Pattern recognition** is essential for solving interview problems quickly
- **Google prioritizes** binary search, sliding window, and dynamic programming
- **Meta emphasizes** graph algorithms and BFS/DFS patterns
- **Amazon combines** algorithmic problems with system design considerations
- **Always discuss** time and space complexity before implementing
- **Practice variations** of each pattern to handle follow-up questions
- **Clean code** matters as much as correct solutions in big tech interviews

## Related Sections

- [Collections Framework](../03-collections-framework/README.md) - Data structures used in algorithm implementations
- [Java 8+ Features](../06-java8-plus-features/README.md) - Streams and functional programming for elegant solutions
- [Performance Optimization](../12-performance-optimization/README.md) - Big O notation and optimization techniques
- [System Design](../14-system-design/README.md) - Scaling algorithms to distributed systems