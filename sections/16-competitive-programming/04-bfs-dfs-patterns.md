# BFS/DFS Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [BFS/DFS Pattern](./README.md) > Question 4

---

## Pattern Overview

BFS (Breadth-First Search) explores level-by-level. DFS (Depth-First Search) explores deep paths first. Both are graph/tree traversal patterns with different use cases.

## Mental Model

```
BFS: Level-order exploration
Queue: [start]
Visit node → Add neighbors → Move to next

DFS: Path exploration
Stack/Recursion: Go deep until dead end, backtrack

BFS = shortest path (unweighted) | DFS = path existence, backtracking
```

## When to Apply

| Scenario | BFS | DFS |
|----------|-----|-----|
| Shortest path | ✓ | ✗ |
| All paths | ✗ | ✓ |
| Cycle detection | ✓ | ✓ |
| Connected components | ✓ | ✓ |
| Topological sort | ✗ | ✓ (via post-order) |

## Short Snippets

### BFS Template (Level Order)
```java
Queue<Integer> queue = new LinkedList<>();
Set<Integer> visited = new HashSet<>();
queue.offer(start);
visited.add(start);

while (!queue.isEmpty()) {
    int size = queue.size();  // level size
    for (int i = 0; i < size; i++) {
        int node = queue.poll();
        // process node
        
        for (int neighbor : graph.get(node)) {
            if (!visited.contains(neighbor)) {
                visited.add(neighbor);
                queue.offer(neighbor);
            }
        }
    }
}
```

### DFS Template
```java
Set<Integer> visited = new HashSet<>();

void dfs(int node, Graph graph) {
    if (visited.contains(node)) return;
    visited.add(node);
    
    // process node
    
    for (int neighbor : graph.get(node)) {
        if (!visited.contains(neighbor)) {
            dfs(neighbor, graph);
        }
    }
}
```

### DFS for Path Finding
```java
List<Integer> path = new ArrayList<>();
Set<Integer> visited = new HashSet<>();

boolean findPath(int start, int end, Graph graph) {
    if (start == end) {
        path.add(start);
        return true;
    }
    
    visited.add(start);
    for (int neighbor : graph.get(start)) {
        if (!visited.contains(neighbor)) {
            if (findPath(neighbor, end, graph)) {
                path.add(start);  // add on backtrack
                return true;
            }
        }
    }
    return false;
}
```

### Matrix DFS (Island Problem)
```java
int[][] dirs = {{0,1},{1,0},{0,-1},{-1,0}};

void dfs(int[][] grid, int i, int j) {
    if (i < 0 || i >= grid.length || j < 0 || j >= grid[0].length 
        || grid[i][j] == 0) return;
    
    grid[i][j] = 0;  // mark visited
    
    for (int[] d : dirs) {
        dfs(grid, i + d[0], j + d[1]);
    }
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Meta** | Very High | Graph problems are Meta's specialty |
| **Google** | High | Often combined with BFS/DFS patterns |
| **Amazon** | High | Tree/graph traversal questions |
| **Microsoft** | High | Standard graph questions |
| **Apple** | Medium | Less emphasis on graph-heavy problems |

## Interview Tips

- **BFS for shortest path** in unweighted graphs
- **DFS for backtracking** (all combinations/permutations)
- **Visited set** prevents infinite loops in graphs
- **Follow-ups**: "Can you do this with O(1) space?" → often requires modifying input

---

**Difficulty**: 🟡 Mid-Level  
**Google Frequency**: High  
**Last Updated**: 2026