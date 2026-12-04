# Topological Sort Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Topological Sort Pattern](./README.md) > Question 9

---

## Pattern Overview

Topological sort orders directed acyclic graph (DAG) vertices so that for every edge u→v, u comes before v. Used for dependency resolution and task scheduling.

## Mental Model

```
Prerequisites: [1→2, 1→3, 2→4, 3→4]

Topological order: 1, 2, 3, 4 (or 1, 3, 2, 4)

Methods:
1. DFS + Post-order: Visit deeply, add to result on backtrack
2. Kahn's (BFS): Process nodes with in-degree 0, remove edges
```

**Key Insight**: Only works on DAGs. If cycle exists, no topological order.

## When to Apply

| Problem Type | Scenario |
|--------------|----------|
| Course prerequisites | "Can finish all courses?" |
| Task scheduling | "What order to execute tasks?" |
| Build systems | "What order to compile files?" |
| Alien dictionary | "Find character order" |

## Short Snippets

### Kahn's Algorithm (BFS)
```java
List<Integer> topologicalSort(int n, int[][] edges) {
    int[] inDegree = new int[n];
    List<Integer>[] graph = new ArrayList[n];
    for (int i = 0; i < n; i++) graph[i] = new ArrayList<>();
    
    // Build graph and calculate in-degrees
    for (int[] edge : edges) {
        graph[edge[0]].add(edge[1]);
        inDegree[edge[1]]++;
    }
    
    Queue<Integer> queue = new LinkedList<>();
    for (int i = 0; i < n; i++) {
        if (inDegree[i] == 0) queue.offer(i);
    }
    
    List<Integer> result = new ArrayList<>();
    while (!queue.isEmpty()) {
        int node = queue.poll();
        result.add(node);
        
        for (int neighbor : graph[node]) {
            inDegree[neighbor]--;
            if (inDegree[neighbor] == 0) {
                queue.offer(neighbor);
            }
        }
    }
    
    return result.size() == n ? result : new ArrayList<>();  // cycle check
}
```

### DFS Approach
```java
boolean hasCycle = false;
int[] visited;  // 0=unvisited, 1=visiting, 2=visited

void dfs(int node, List<Integer>[] graph, Stack<Integer> stack) {
    if (hasCycle) return;
    
    visited[node] = 1;  // mark as visiting
    
    for (int neighbor : graph[node]) {
        if (visited[neighbor] == 1) {
            hasCycle = true;  // back edge = cycle
            return;
        }
        if (visited[neighbor] == 0) {
            dfs(neighbor, graph, stack);
        }
    }
    
    visited[node] = 2;  // mark as visited
    stack.push(node);  // post-order
}
```

### Course Schedule
```java
boolean canFinish(int numCourses, int[][] prerequisites) {
    int[] inDegree = new int[numCourses];
    List<Integer>[] graph = new ArrayList[numCourses];
    for (int i = 0; i < numCourses; i++) graph[i] = new ArrayList<>();
    
    for (int[] pre : prerequisites) {
        graph[pre[1]].add(pre[0]);
        inDegree[pre[0]]++;
    }
    
    Queue<Integer> queue = new LinkedList<>();
    for (int i = 0; i < numCourses; i++) {
        if (inDegree[i] == 0) queue.offer(i);
    }
    
    int count = 0;
    while (!queue.isEmpty()) {
        int course = queue.poll();
        count++;
        
        for (int next : graph[course]) {
            inDegree[next]--;
            if (inDegree[next] == 0) queue.offer(next);
        }
    }
    
    return count == numCourses;
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Meta** | High | Build systems and dependency problems |
| **Google** | Medium | Occasionally in system design + algo |
| **Amazon** | Medium | Warehouse/logistics scheduling |
| **Microsoft** | Medium | Build system scenarios |
| **Apple** | Low | Rarely asks topological sort |

## Interview Tips

- **Kahn's vs DFS**: Kahn's easier to implement, DFS more elegant
- **Cycle detection**: If result.size() != n, there's a cycle
- **Multiple valid orders**: Any valid topological sort is acceptable
- **Follow-ups**: "Find all possible orders?" → backtracking on valid next nodes

---

**Difficulty**: 🟠 Senior  
**Google Frequency**: Medium  
**Last Updated**: 2026