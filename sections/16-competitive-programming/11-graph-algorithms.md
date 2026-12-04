# Graph Algorithms Pattern

[Home](../../README.md) > [Competitive Programming](./README.md) > [Graph Algorithms Pattern](./README.md) > Question 11

---

## Pattern Overview

Graph algorithms solve problems on nodes (vertices) connected by edges. Covers shortest path, minimum spanning tree, and network flow problems.

## Mental Model

```
Graph representations:
1. Adjacency List: Map<Integer, List<Integer>>  [most common]
2. Adjacency Matrix: int[][]  [dense graphs]
3. Edge List: List<int[]>  [union-find, MST]

Common algorithms:
- Shortest path: BFS (unweighted), Dijkstra (weighted)
- MST: Prim's, Kruskal's
- All-pairs: Floyd-Warshall
```

**Key Insight**: Choose algorithm based on graph properties (weighted/unweighted, dense/sparse).

## When to Apply

| Problem | Algorithm | Complexity |
|---------|-----------|------------|
| Shortest path (unweighted) | BFS | O(V+E) |
| Shortest path (weighted, non-negative) | Dijkstra | O((V+E) log V) |
| Shortest path (negative edges) | Bellman-Ford | O(VE) |
| All-pairs shortest path | Floyd-Warshall | O(V³) |
| Minimum spanning tree | Kruskal's/Prim's | O(E log E) |

## Short Snippets

### Dijkstra's Algorithm
```java
int[] dijkstra(int n, List<int[]>[] graph, int start) {
    int[] dist = new int[n];
    Arrays.fill(dist, Integer.MAX_VALUE);
    dist[start] = 0;
    
    PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[1] - b[1]);
    pq.offer(new int[]{start, 0});
    
    while (!pq.isEmpty()) {
        int[] curr = pq.poll();
        int node = curr[0], d = curr[1];
        
        if (d > dist[node]) continue;  // already processed
        
        for (int[] edge : graph[node]) {
            int neighbor = edge[0], weight = edge[1];
            int newDist = dist[node] + weight;
            
            if (newDist < dist[neighbor]) {
                dist[neighbor] = newDist;
                pq.offer(new int[]{neighbor, newDist});
            }
        }
    }
    return dist;
}
```

### Bellman-Ford (Negative Edges)
```java
int[] bellmanFord(int n, int[][] edges, int start) {
    int[] dist = new int[n];
    Arrays.fill(dist, Integer.MAX_VALUE);
    dist[start] = 0;
    
    // Relax edges V-1 times
    for (int i = 0; i < n - 1; i++) {
        for (int[] edge : edges) {
            int u = edge[0], v = edge[1], w = edge[2];
            if (dist[u] != Integer.MAX_VALUE && dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
            }
        }
    }
    
    // Check for negative cycles
    for (int[] edge : edges) {
        int u = edge[0], v = edge[1], w = edge[2];
        if (dist[u] != Integer.MAX_VALUE && dist[u] + w < dist[v]) {
            return null;  // negative cycle detected
        }
    }
    return dist;
}
```

### Kruskal's MST (Union-Find)
```java
int kruskalMST(int n, int[][] edges) {
    Arrays.sort(edges, (a, b) -> a[2] - b[2]);  // sort by weight
    UnionFind uf = new UnionFind(n);
    
    int mstWeight = 0;
    int edgesUsed = 0;
    
    for (int[] edge : edges) {
        int u = edge[0], v = edge[1], w = edge[2];
        
        if (uf.union(u, v)) {
            mstWeight += w;
            edgesUsed++;
            if (edgesUsed == n - 1) break;  // MST complete
        }
    }
    
    return edgesUsed == n - 1 ? mstWeight : -1;  // -1 if not connected
}
```

### Floyd-Warshall (All-Pairs Shortest Path)
```java
int[][] floydWarshall(int n, int[][] graph) {
    int[][] dist = new int[n][n];
    
    // Initialize
    for (int i = 0; i < n; i++) {
        Arrays.fill(dist[i], Integer.MAX_VALUE / 2);
        dist[i][i] = 0;
    }
    
    // Add edges
    for (int[] edge : graph) {
        dist[edge[0]][edge[1]] = edge[2];
    }
    
    // DP: Try all intermediate vertices
    for (int k = 0; k < n; k++) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                dist[i][j] = Math.min(dist[i][j], dist[i][k] + dist[k][j]);
            }
        }
    }
    
    return dist;
}
```

### Prim's MST
```java
int primMST(int n, List<int[]>[] graph) {
    boolean[] inMST = new boolean[n];
    PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[1] - b[1]);
    pq.offer(new int[]{0, 0});  // {node, weight}
    
    int mstWeight = 0;
    int edgesUsed = 0;
    
    while (!pq.isEmpty() && edgesUsed < n) {
        int[] curr = pq.poll();
        int node = curr[0], weight = curr[1];
        
        if (inMST[node]) continue;
        
        inMST[node] = true;
        mstWeight += weight;
        edgesUsed++;
        
        for (int[] edge : graph[node]) {
            int neighbor = edge[0], edgeWeight = edge[1];
            if (!inMST[neighbor]) {
                pq.offer(new int[]{neighbor, edgeWeight});
            }
        }
    }
    
    return edgesUsed == n ? mstWeight : -1;
}
```

## Google Frequency vs Other Companies

| Company | Frequency | Why |
|---------|-----------|-----|
| **Meta** | Very High | Maps, social graphs, network problems |
| **Google** | High | Maps, infrastructure, network optimization |
| **Amazon** | High | Logistics, delivery networks |
| **Microsoft** | High | Network and infrastructure problems |
| **Netflix** | Medium | Content delivery networks |

## Interview Tips

- **Graph representation**: Usually adjacency list for sparse graphs
- **Dijkstra vs Bellman-Ford**: Dijkstra faster but can't handle negative weights
- **MST use cases**: Network design, clustering problems
- **Follow-ups**: "What if graph is dense?" → Consider adjacency matrix

---

**Difficulty**: 🟠 Senior  
**Google Frequency**: High  
**Last Updated**: 2026