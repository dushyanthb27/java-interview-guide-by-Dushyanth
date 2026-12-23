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

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `iterator()` | Returns iterator over elements | O(1) | 1.2 |
| `forEach(Consumer action)` | Performs action for each element | O(n) | 8 |
| `spliterator()` | Creates Spliterator for parallel processing | O(1) | 8 |

</details>

<details open style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1.1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📂 1.1 Collection&lt;E&gt; extends Iterable&lt;T&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.9rem;">(Base Contract)</span></summary>

> **Description:** Fundamental contract for single-element collections (size, add, remove, streams).

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 1.1.0 Collection Methods</summary>

#### Basic Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `add(E e)` | Adds element to collection | O(1) avg | 1.2 |
| `remove(Object o)` | Removes first occurrence | O(n) | 1.2 |
| `contains(Object o)` | Checks if element exists | O(n) | 1.2 |
| `size()` | Returns number of elements | O(1) | 1.2 |
| `isEmpty()` | Checks if collection is empty | O(1) | 1.2 |
| `clear()` | Removes all elements | O(n) | 1.2 |

#### Bulk & Stream Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `addAll(Collection c)` | Adds all elements | O(m) | 1.2 |
| `removeAll(Collection c)` | Removes matching elements | O(n*m) | 1.2 |
| `stream()` | Creates sequential stream | O(1) | 8 |
| `removeIf(Predicate)` | Removes matching elements | O(n) | 8 |

</details>

<details style="border-left: 3px solid #f9826c; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📁 1.1.1 List&lt;E&gt; extends Collection&lt;E&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.85rem;">(Ordered Sequence)</span></summary>

> **Contract:** Ordered sequence, index-based positional access, allows duplicate elements.

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 List Methods & Java 21 Sequenced API</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `get(int index)` | Gets element at index | O(1) ArrayList, O(n) LinkedList | 1.2 |
| `set(int index, E e)` | Replaces element at index | O(1) | 1.2 |
| `add(int index, E e)` | Inserts at index | O(n) | 1.2 |
| `subList(from, to)` | Range view (not copy!) | O(1) | 1.2 |
| `getFirst()` / `getLast()` | Gets first/last element | O(1) | 21 |
| `reversed()` | Returns reversed view | O(1) | 21 |

</details>

<details style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">🔹 Concrete Implementations (ArrayList, LinkedList, Vector, Stack)</summary>

- **ArrayList&lt;E&gt;**: Resizable array. `O(1)` random access, `1.5×` capacity growth.
- **LinkedList&lt;E&gt;**: Doubly-linked list. `O(1)` ends insertion, high memory overhead (~40 bytes/node).
- **Vector&lt;E&gt; / Stack&lt;E&gt;**: Legacy synchronized array & LIFO stack.

</details>

</div>
</details>

<details style="border-left: 3px solid #db6d28; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📁 1.1.2 Set&lt;E&gt; extends Collection&lt;E&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.85rem;">(Unique Elements)</span></summary>

> **Contract:** Contains no duplicate elements based on `equals()`. At most one `null`.

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 Set Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `Set.of(E...)` | Creates immutable set | O(n) | 9 |
| `Set.copyOf(Collection)` | Immutable copy | O(n) | 10 |

</details>

<details style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">🔹 Concrete Implementations (HashSet, LinkedHashSet, TreeSet)</summary>

- **HashSet&lt;E&gt;**: Backed by HashMap. `O(1)` average operations, unordered.
- **LinkedHashSet&lt;E&gt;**: Maintains predictable insertion order via doubly-linked list.
- **TreeSet&lt;E&gt;**: NavigableSet backed by Red-Black Tree. `O(log n)` sorted order.

</details>

</div>
</details>

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📁 1.1.3 Queue&lt;E&gt; / Deque&lt;E&gt; extends Collection&lt;E&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.85rem;">(FIFO & Double-Ended)</span></summary>

> **Contract:** Designed for holding elements prior to processing (FIFO or LIFO).

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 Queue & Deque Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `offer(E e)` / `poll()` | Insert / Remove head | O(1) | 1.5 |
| `peek()` | Inspect head | O(1) | 1.5 |
| `offerFirst()` / `offerLast()` | Double-ended insertion | O(1) | 1.6 |

</details>

<details style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">🔹 Concrete Implementations (ArrayDeque, PriorityQueue, BlockingQueue)</summary>

- **ArrayDeque&lt;E&gt;**: Resizable circular array. Preferred over LinkedList for queues/stacks.
- **PriorityQueue&lt;E&gt;**: Binary min/max heap. Priority ordered.
- **BlockingQueue&lt;E&gt;**: Thread-safe queue with blocking `put()` and `take()`.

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
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `put(K key, V value)` | Adds or replaces entry | O(1) HashMap | 1.2 |
| `get(Object key)` | Gets value by key | O(1) HashMap | 1.2 |
| `remove(Object key)` | Removes entry | O(1) HashMap | 1.2 |
| `containsKey(Object key)` | Checks if key exists | O(1) HashMap | 1.2 |
| `size()` | Returns entry count | O(1) | 1.2 |

#### Java 8+ Functional Methods
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `getOrDefault(K, V)` | Gets value or default | O(1) | 8 |
| `putIfAbsent(K, V)` | Puts only if key absent | O(1) | 8 |
| `computeIfAbsent(K, Function)` | Computes value if absent | O(1) | 8 |
| `merge(K, V, BiFunction)` | Merges values | O(1) | 8 |

</details>

#### Map Implementations

- **🔹 HashMap&lt;K,V&gt;**: Hash table with Red-Black treeification (when bucket > 8). `O(1)` avg.
- **🔹 LinkedHashMap&lt;K,V&gt;**: Insertion or access order (ideal for LRU Cache via `removeEldestEntry()`).
- **🌲 TreeMap&lt;K,V&gt;**: NavigableMap backed by Red-Black Tree. Sorted keys (`O(log n)`).
- **🔒 ConcurrentHashMap&lt;K,V&gt;**: Thread-safe with lock-free reads and striped CAS writes.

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
