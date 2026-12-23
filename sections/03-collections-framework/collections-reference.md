# Java Collections Framework - Complete Method Reference

[← Back to Collections Framework](./README.md)

---

## 📋 Table of Contents

- [Visual Hierarchy](#visual-hierarchy)
- [Collection Interface Explorer Tree](#collection-interface-explorer-tree)
- [Map Interface Tree](#map-interface-tree)
- [Quick Reference by Complexity](#quick-reference-by-complexity)
- [Method Index](#method-index)

---

## Visual Hierarchy

```text
┌─────────────────────────────────────────────────────────────────────┐
│                         Iterable<T>                                 │
│                     (Root of everything)                            │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                ┌───────────────┴───────────────┐
                │                               │
        ┌───────▼────────┐              ┌──────▼──────┐
        │ Collection<E>   │              │   Map<K,V>  │
        │  (Single items) │              │ (Key-Value) │
        └───────┬─────────┘              └──────┬──────┘
                │                               │
        ┌───────┴────────┬──────────┬───────────┴───────────┬─────────────┐
        │                │          │                       │             │
    ┌───▼────┐      ┌───▼────┐  ┌──▼─────┐           ┌────▼────┐   ┌────▼─────┐
    │ List   │      │  Set   │  │ Queue  │           │ HashMap │   │ TreeMap  │
    │ (Order)│      │(Unique)│  │ (FIFO) │           │(O(1))   │   │(O(log n))│
    └────────┘      └────────┘  └────────┘           └─────────┘   └──────────┘
```

---

## Collection Interface Explorer Tree

<details open style="margin-left: 0px; border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 1.15rem; font-weight: bold; cursor: pointer; padding: 8px 0;">📂 1. Iterable&lt;T&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.9rem;">(Root Interface)</span></summary>

> **Description:** Enables enhanced for-loops (`for (T x : collection)`) and stream spliterators.

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 1.0.1 Iterable Methods</summary>

| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `iterator()`<br>`Iterator<String> it = list.iterator();` | Returns iterator over elements | O(1) | 1.2 |
| `forEach(Consumer)`<br>`list.forEach(System.out::println);` | Performs action for each element | O(n) | 8 |
| `spliterator()`<br>`Spliterator<String> s = list.spliterator();` | Creates Spliterator for parallel processing | O(1) | 8 |

</details>

<details open style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1.1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📂 1.1 Collection&lt;E&gt; extends Iterable&lt;T&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.9rem;">(Base Contract)</span></summary>

> **Description:** Fundamental contract for single-element collections (size, add, remove, streams).

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 1.1.0 Collection Methods</summary>

#### Basic Operations
| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `add(E e)`<br>`boolean ok = col.f("Item");` | Adds element to collection | O(1) avg | 1.2 |
| `remove(Object o)`<br>`col.remove("Item");` | Removes first occurrence | O(n) | 1.2 |
| `contains(Object o)`<br>`boolean has = col.contains("Item");` | Checks if element exists | O(n) | 1.2 |
| `size()`<br>`int n = col.size();` | Returns number of elements | O(1) | 1.2 |
| `isEmpty()`<br>`boolean empty = col.isEmpty();` | Checks if collection is empty | O(1) | 1.2 |
| `clear()`<br>`col.clear();` | Removes all elements | O(n) | 1.2 |

#### Bulk & Stream Operations
| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `addAll(Collection c)`<br>`col.addAll(otherCol);` | Adds all elements | O(m) | 1.2 |
| `removeAll(Collection c)`<br>`col.removeAll(otherCol);` | Removes matching elements | O(n*m) | 1.2 |
| `stream()`<br>`Stream<E> st = col.stream();` | Creates sequential stream | O(1) | 8 |
| `removeIf(Predicate)`<br>`col.removeIf(s -> s.isEmpty());` | Removes matching elements | O(n) | 8 |

</details>

<details style="border-left: 3px solid #f9826c; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📁 1.1.1 List&lt;E&gt; extends Collection&lt;E&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.85rem;">(Ordered Sequence)</span></summary>

> **Contract:** Ordered sequence, index-based positional access, allows duplicate elements.

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 List Methods & Java 21 Sequenced API</summary>

| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `get(int index)`<br>`String item = list.get(0);` | Gets element at index | O(1) ArrayList, O(n) LinkedList | 1.2 |
| `set(int index, E e)`<br>`list.set(0, "New");` | Replaces element at index | O(1) | 1.2 |
| `add(int index, E e)`<br>`list.add(0, "First");` | Inserts at index | O(n) | 1.2 |
| `subList(from, to)`<br>`List<E> sub = list.subList(1, 3);` | Range view (not copy!) | O(1) | 1.2 |
| `getFirst()` / `getLast()`<br>`String first = list.getFirst();` | Gets first/last element | O(1) | 21 |
| `reversed()`<br>`List<E> rev = list.reversed();` | Returns reversed view | O(1) | 21 |

</details>

<details style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">🔹 Concrete Implementations (ArrayList, LinkedList, Vector, Stack)</summary>

<div style="margin: 12px 0;">

#### 🔸 ArrayList&lt;E&gt; (Resizable Dynamic Array)
- **Characteristics**: Fast random access `O(1)`, amortized `O(1)` append, `1.5×` capacity growth strategy.
- **Example Usage**:
  ```java
  List<String> list = new ArrayList<>();
  list.add("Apple");       // O(1) amortized
  String item = list.get(0); // O(1)
  ```
- **Complexity Breakdown**: `get(i)`: O(1) | `add(e)`: O(1) amortized | `add(0, e)`: O(n) | `contains(o)`: O(n)

#### 🔸 LinkedList&lt;E&gt; (Doubly-Linked List)
- **Characteristics**: Fast insertions/deletions at ends `O(1)`, but `O(n)` random access with ~40 bytes node overhead.
- **Example Usage**:
  ```java
  Deque<String> stack = new LinkedList<>();
  stack.push("Task 1");    // O(1)
  String top = stack.pop(); // O(1)
  ```
- **Complexity Breakdown**: `addFirst()` / `removeFirst()`: O(1) | `get(i)`: O(n)

#### 🔸 Vector&lt;E&gt; &amp; Stack&lt;E&gt; (Legacy Synchronized)
- **Characteristics**: Thread-safe synchronized dynamic array. Superseded by `ArrayList` and `ArrayDeque`.
- **Example Usage**:
  ```java
  Vector<String> vec = new Vector<>();
  vec.add("ThreadSafe");
  ```
- **Complexity Breakdown**: Operations same as `ArrayList` plus method-level synchronization overhead.

</div>

</details>

</div>
</details>

<details style="border-left: 3px solid #db6d28; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📁 1.1.2 Set&lt;E&gt; extends Collection&lt;E&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.85rem;">(Unique Elements)</span></summary>

> **Contract:** Contains no duplicate elements based on `equals()`. At most one `null`.

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 Set Methods</summary>

| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `Set.of(E...)`<br>`Set<String> s = Set.of("A", "B");` | Creates immutable set | O(n) | 9 |
| `Set.copyOf(Collection)`<br>`Set<String> copy = Set.copyOf(list);` | Immutable copy | O(n) | 10 |

</details>

<details style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">🔹 Concrete Implementations (HashSet, LinkedHashSet, TreeSet)</summary>

<div style="margin: 12px 0;">

#### 🔸 HashSet&lt;E&gt; (Hash Table)
- **Characteristics**: Unordered set backed by a HashMap. Allows one `null`.
- **Example Usage**:
  ```java
  Set<String> set = new HashSet<>();
  set.add("Unique");       // O(1)
  boolean has = set.contains("Unique"); // O(1)
  ```
- **Complexity Breakdown**: `add()` / `remove()` / `contains()`: O(1) average

#### 🔸 LinkedHashSet&lt;E&gt; (Hash Table + Doubly-Linked List)
- **Characteristics**: Maintains predictable insertion order iteration.
- **Example Usage**:
  ```java
  Set<String> orderedSet = new LinkedHashSet<>();
  orderedSet.add("First");
  orderedSet.add("Second"); // Iterates in insertion order
  ```
- **Complexity Breakdown**: `add()` / `remove()` / `contains()`: O(1)

#### 🔸 TreeSet&lt;E&gt; (NavigableSet / Red-Black Tree)
- **Characteristics**: Elements are sorted in natural or custom Comparator order.
- **Example Usage**:
  ```java
  NavigableSet<Integer> sorted = new TreeSet<>();
  sorted.add(5); sorted.add(2);
  Integer ceiling = sorted.ceiling(3); // returns 5
  ```
- **Complexity Breakdown**: `add()` / `remove()` / `contains()` / `ceiling()`: O(log n)

</div>

</details>

</div>
</details>

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📁 1.1.3 Queue&lt;E&gt; / Deque&lt;E&gt; extends Collection&lt;E&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.85rem;">(FIFO & Double-Ended)</span></summary>

> **Contract:** Designed for holding elements prior to processing (FIFO or LIFO).

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 Queue & Deque Methods</summary>

| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `offer(E e)` / `poll()`<br>`queue.offer("Task"); String t = queue.poll();` | Insert / Remove head | O(1) | 1.5 |
| `peek()`<br>`String next = queue.peek();` | Inspect head | O(1) | 1.5 |
| `offerFirst()` / `offerLast()`<br>`deque.offerFirst("Head");` | Double-ended insertion | O(1) | 1.6 |

</details>

<details style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">🔹 Concrete Implementations (ArrayDeque, PriorityQueue, BlockingQueue)</summary>

<div style="margin: 12px 0;">

#### 🔸 ArrayDeque&lt;E&gt; (Circular Resizable Array)
- **Characteristics**: Highly optimized for queue and stack usage. Faster than `LinkedList` with zero node overhead.
- **Example Usage**:
  ```java
  Deque<String> queue = new ArrayDeque<>();
  queue.offerLast("Job 1"); // O(1)
  String job = queue.pollFirst(); // O(1)
  ```
- **Complexity Breakdown**: `offer()` / `poll()` / `peek()`: O(1)

#### 🔸 PriorityQueue&lt;E&gt; (Binary Heap)
- **Characteristics**: Elements ordered by priority (natural or Comparator).
- **Example Usage**:
  ```java
  Queue<Integer> pq = new PriorityQueue<>();
  pq.offer(10); pq.offer(2); // Min-heap by default
  int min = pq.poll(); // returns 2
  ```
- **Complexity Breakdown**: `offer()` / `poll()`: O(log n) | `peek()`: O(1)

#### 🔸 BlockingQueue&lt;E&gt; (Thread-Safe Queue)
- **Characteristics**: Supports blocking operations when queue is full or empty (Producer-Consumer pattern).
- **Example Usage**:
  ```java
  BlockingQueue<String> bq = new ArrayBlockingQueue<>(100);
  bq.put("Message"); // Blocks if full
  String msg = bq.take(); // Blocks if empty
  ```
- **Complexity Breakdown**: `put()` / `take()`: O(1) (with synchronization/blocking wait)

</div>

</details>

</div>
</details>

</div>
</details>

</div>
</details>

---

## Map Interface Tree

### 🗺️ 2. Map&lt;K,V&gt;
> **Contract:** Key-to-value mappings. Keys are unique; lives in a **separate hierarchy** from `Collection`.

<details>
<summary><b>📖 Map Methods (CRUD, Bulk, Java 8 Functional)</b></summary>

#### Basic Operations
| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `put(K key, V value)`<br>`map.put("Key", 100);` | Adds or replaces entry | O(1) HashMap | 1.2 |
| `get(Object key)`<br>`Integer val = map.get("Key");` | Gets value by key | O(1) HashMap | 1.2 |
| `remove(Object key)`<br>`map.remove("Key");` | Removes entry | O(1) HashMap | 1.2 |
| `containsKey(Object key)`<br>`boolean has = map.containsKey("Key");` | Checks if key exists | O(1) HashMap | 1.2 |
| `size()`<br>`int size = map.size();` | Returns entry count | O(1) | 1.2 |

#### Java 8+ Functional Methods
| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `getOrDefault(K, V)`<br>`int v = map.getOrDefault("K", 0);` | Gets value or default | O(1) | 8 |
| `putIfAbsent(K, V)`<br>`map.putIfAbsent("K", 10);` | Puts only if key absent | O(1) | 8 |
| `computeIfAbsent(K, Function)`<br>`map.computeIfAbsent("K", k -> new List<>());` | Computes value if absent | O(1) | 8 |
| `merge(K, V, BiFunction)`<br>`map.merge("K", 1, Integer::sum);` | Merges values | O(1) | 8 |

</details>

#### Map Implementations

<div style="margin: 12px 0;">

#### 🔸 HashMap&lt;K,V&gt; (Hash Table with Treeification)
- **Characteristics**: Hash table with Red-Black treeification when bucket size > 8. Allows one `null` key.
- **Example Usage**:
  ```java
  Map<String, String> map = new HashMap<>();
  map.put("US", "Washington");
  String capital = map.get("US"); // O(1)
  ```
- **Complexity Breakdown**: `put()` / `get()` / `remove()`: O(1) average

#### 🔸 LinkedHashMap&lt;K,V&gt; (Hash Table + Doubly-Linked List)
- **Characteristics**: Preserves insertion or access order. Perfect for LRU caches.
- **Example Usage**:
  ```java
  Map<String, String> lru = new LinkedHashMap<>(16, 0.75f, true) {
      protected boolean removeEldestEntry(Map.Entry eldest) { return size() > 100; }
  };
  ```
- **Complexity Breakdown**: `put()` / `get()`: O(1)

#### 🔸 TreeMap&lt;K,V&gt; (NavigableMap / Red-Black Tree)
- **Characteristics**: Keys are sorted in natural or custom Comparator order.
- **Example Usage**:
  ```java
  NavigableMap<String, Integer> treeMap = new TreeMap<>();
  treeMap.put("Zebra", 1);
  String firstKey = treeMap.firstKey(); // "Zebra"
  ```
- **Complexity Breakdown**: `put()` / `get()` / `floorKey()`: O(log n)

#### 🔸 ConcurrentHashMap&lt;K,V&gt; (Thread-Safe Concurrent Hash Table)
- **Characteristics**: Lock-free reads and striped CAS bucket locks for high concurrent writes. Disallows `null`.
- **Example Usage**:
  ```java
  ConcurrentMap<String, Integer> cmap = new ConcurrentHashMap<>();
  cmap.putIfAbsent("Counter", 0);
  ```
- **Complexity Breakdown**: `put()` / `get()`: O(1) concurrent

</div>

---

## Quick Reference by Complexity

### ⚡ O(1) - Constant Time Operations
- **ArrayList**: `get(index)`, `set()`, `add(e)` (amortized)
- **LinkedList**: `addFirst()`, `addLast()`, `removeFirst()`, `removeLast()`
- **HashSet / HashMap**: `add()`, `remove()`, `contains()`, `get()`, `put()`
- **ArrayDeque**: `offer()`, `poll()`, `peek()`, `push()`, `pop()`

### 📊 O(n) - Linear Time Operations
- **All Collections**: `contains(o)` (non-hash), `remove(o)`, `clear()`, `toArray()`
- **ArrayList**: `add(index, e)`, `remove(index)`, `indexOf()`

### 🌲 O(log n) - Logarithmic Time (Sorted Structures)
- **TreeSet / TreeMap**: `add()`, `put()`, `remove()`, `first()`, `last()`, `floor()`, `ceiling()`
- **PriorityQueue**: `offer()`, `poll()`

### 🐌 O(n log n) - Linearithmic Time
- `List.sort(Comparator)` / `Collections.sort(List)` (TimSort algorithm)

---

## Method Index

### By Java Version
- **Java 1.2**: `Collection`, `List`, `Set`, `Map`, `ArrayList`, `LinkedList`, `HashSet`, `TreeSet`, `HashMap`, `TreeMap`
- **Java 1.5**: `Queue`, `PriorityQueue`, `ConcurrentHashMap`, `BlockingQueue`
- **Java 1.6**: `NavigableSet`, `NavigableMap`, `Deque`, `ArrayDeque`, `floor()`, `ceiling()`
- **Java 8**: `forEach()`, `removeIf()`, `replaceAll()`, `stream()`, `computeIfAbsent()`, `merge()`
- **Java 9**: `List.of()`, `Set.of()`, `Map.of()`
- **Java 10**: `List.copyOf()`, `Set.copyOf()`, `Map.copyOf()`
- **Java 21**: `SequencedCollection`, `SequencedSet`, `SequencedMap`, `getFirst()`, `getLast()`, `reversed()`

---

## 🔗 Related Resources

- [Interactive Collections Explorer](../../java_collections_explorer.html) - Visual interactive tree & matrix
- [Collection Performance Comparison](./18-collection-performance.md) - Detailed benchmarks
- [Thread-Safe Collections](./19-thread-safe-collections.md) - Concurrent collections guide

---

[← Back to Collections Framework](./README.md) | [Home](../../README.md)
