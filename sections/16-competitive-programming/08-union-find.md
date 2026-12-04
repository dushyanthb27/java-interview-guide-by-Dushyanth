# Union-Find (Disjoint Set Union) Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Union-Find Pattern](./README.md) > Question 8

---

## Pattern Overview

Union-Find (Disjoint Set Union) efficiently tracks and merges disjoint sets. Used for connectivity problems and dynamic grouping.

## Mental Model

```
Operations:
- find(x): Which set does x belong to? (return root)
- union(x, y): Merge sets containing x and y

Optimization:
- Path compression: Point nodes directly to root during find
- Union by rank: Attach smaller tree under larger tree

Time: Nearly O(1) per operation (amortized)
```

**Key Insight**: Perfect for "are these connected?" and "how many groups?" problems.

## When to Apply

| Problem Type | Use Case |
|--------------|----------|
| Connected components | Number of islands, friend circles |
| Cycle detection | Detect cycle in undirected graph |
| Minimum spanning tree | Kruskal's algorithm |
| Dynamic connectivity | Online queries about connectivity |

## Short Snippets

### Basic Union-Find
```java
class UnionFind {
    int[] parent;
    int[] rank;
    
    UnionFind(int n) {
        parent = new int[n];
        rank = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
    }
    
    int find(int x) {
        if (parent[x] != x) {
            parent[x] = find(parent[x]);  // path compression
        }
        return parent[x];
    }
    
    boolean union(int x, int y) {
        int rootX = find(x);
        int rootY = find(y);
        
        if (rootX == rootY) return false;  // already connected
        
        // Union by rank
        if (rank[rootX] < rank[rootY]) {
            parent[rootX] = rootY;
        } else if (rank[rootX] > rank[rootY]) {
            parent[rootY] = rootX;
        } else {
            parent[rootY] = rootX;
            rank[rootX]++;
        }
        return true;
    }
    
    boolean connected(int x, int y) {
        return find(x) == find(y);
    }
}
```

### Number of Connected Components
```java
int countComponents(int n, int[][] edges) {
    UnionFind uf = new UnionFind(n);
    
    for (int[] edge : edges) {
        uf.union(edge[0], edge[1]);
    }
    
    Set<Integer> roots = new HashSet<>();
    for (int i = 0; i < n; i++) {
        roots.add(uf.find(i));
    }
    return roots.size();
}
```

### Detect Cycle in Undirected Graph
```java
boolean hasCycle(int n, int[][] edges) {
    UnionFind uf = new UnionFind(n);
    
    for (int[] edge : edges) {
        if (!uf.union(edge[0], edge[1])) {
            return true;  // adding this edge creates a cycle
        }
    }
    return false;
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Meta** | High | Graph connectivity is their specialty |
| **Google** | Medium | Occasionally in harder graph problems |
| **Amazon** | Medium | Network/warehouse connectivity scenarios |
| **Microsoft** | Medium | Standard graph problems |
| **Apple** | Low | Rarely asks Union-Find |

## Interview Tips

- **Path compression** is critical for performance
- **Union by rank** prevents tree from becoming linear
- **Count components**: Use set of roots
- **Follow-ups**: "Can you do this online?" → Yes, Union-Find is perfect for online queries

---

**Difficulty**: 🟠 Senior  
**Google Frequency**: Medium  
**Last Updated**: 2026