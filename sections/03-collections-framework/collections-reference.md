# Java Collections Framework - Complete Method Reference

[← Back to Collections Framework](./README.md)

---

## 📋 Table of Contents

- [Visual Hierarchy](#visual-hierarchy)
- [Collection Interface Tree](#collection-interface-tree)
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

## Collection Interface Tree

### 🌳 1. Iterable&lt;T&gt;
> **Root Interface** — Enables enhanced for-loops and stream spliterators

<details>
<summary><b>Iterable Methods</b></summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `iterator()` | Returns iterator over elements | O(1) | 1.2 |
| `forEach(Consumer action)` | Performs action for each element | O(n) | 8 |
| `spliterator()` | Creates Spliterator for parallel processing | O(1) | 8 |

</details>

---

### 📦 1.1 Collection&lt;E&gt; extends Iterable&lt;T&gt;
> **Base Interface** — Fundamental contract for single-element collections

<details>
<summary><b>Collection Methods (Basic, Bulk, Streams, Array)</b></summary>

#### Basic Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `add(E e)` | Adds element to collection | O(1) avg | 1.2 |
| `remove(Object o)` | Removes first occurrence | O(n) | 1.2 |
| `contains(Object o)` | Checks if element exists | O(n) | 1.2 |
| `size()` | Returns number of elements | O(1) | 1.2 |
| `isEmpty()` | Checks if collection is empty | O(1) | 1.2 |
| `clear()` | Removes all elements | O(n) | 1.2 |

#### Bulk Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `addAll(Collection c)` | Adds all elements from collection | O(m) | 1.2 |
| `removeAll(Collection c)` | Removes all matching elements | O(n*m) | 1.2 |
| `retainAll(Collection c)` | Keeps only matching elements | O(n*m) | 1.2 |
| `containsAll(Collection c)` | Checks if all elements exist | O(n*m) | 1.2 |

#### Java 8+ Functional Methods
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `stream()` | Creates sequential stream | O(1) | 8 |
| `parallelStream()` | Creates parallel stream | O(1) | 8 |
| `removeIf(Predicate)` | Removes matching elements | O(n) | 8 |
| `forEach(Consumer)` | Performs action on each | O(n) | 8 |

#### Array Conversion
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `toArray()` | Converts to Object array | O(n) | 1.2 |
| `toArray(T[] a)` | Converts to typed array | O(n) | 1.2 |

</details>

---

### 🎯 1.1.1 List&lt;E&gt; extends Collection&lt;E&gt;
> **Contract:** Ordered sequence, allows duplicate elements, index-based positional access

<details>
<summary><b>List Methods (Positional Access, Search, Range, Java 21)</b></summary>

#### Positional Access
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `get(int index)` | Gets element at index | O(1) ArrayList, O(n) LinkedList | 1.2 |
| `set(int index, E e)` | Replaces element at index | O(1) | 1.2 |
| `add(int index, E e)` | Inserts at index | O(n) | 1.2 |
| `remove(int index)` | Removes at index | O(n) | 1.2 |

#### Search Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `indexOf(Object o)` | First index of element | O(n) | 1.2 |
| `lastIndexOf(Object o)` | Last index of element | O(n) | 1.2 |

#### List Views & Iteration
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `subList(int from, int to)` | Returns range view (not copy!) | O(1) | 1.2 |
| `listIterator()` | Bidirectional iterator from start | O(1) | 1.2 |
| `listIterator(int index)` | Bidirectional iterator from index | O(n) | 1.2 |

#### Java 8+ Methods
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `sort(Comparator c)` | Sorts list in-place | O(n log n) | 8 |
| `replaceAll(UnaryOperator)` | Transforms all elements | O(n) | 8 |

#### Java 21 Sequenced Collections
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `getFirst()` | Gets first element | O(1) | 21 |
| `getLast()` | Gets last element | O(1) | 21 |
| `addFirst(E e)` | Adds to beginning | O(n) ArrayList, O(1) LinkedList | 21 |
| `addLast(E e)` | Adds to end | O(1) | 21 |
| `removeFirst()` | Removes first element | O(n) ArrayList, O(1) LinkedList | 21 |
| `removeLast()` | Removes last element | O(1) | 21 |
| `reversed()` | Returns reversed view | O(1) | 21 |

#### Factory Methods (Immutable)
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `List.of(E...)` | Creates immutable list | O(n) | 9 |
| `List.copyOf(Collection)` | Immutable copy | O(n) | 10 |

</details>

#### List Implementations

#### 🔹 ArrayList&lt;E&gt;
> **Type:** Dynamic Array | **Random Access:** O(1) | **Since:** Java 1.2

- **Fast random access**: `get(index)` is O(1)
- **Fast append**: `add(e)` is amortized O(1)
- **Slow insertion/deletion**: `add(0, e)` and `remove(0)` are O(n)
- **Growth strategy**: Increases capacity by 1.5× when full
- **Memory**: Highly compact (stores object references in contiguous array)

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `ensureCapacity(int min)` | Pre-allocates array capacity | O(n) | 1.2 |
| `trimToSize()` | Reduces capacity to current size | O(n) | 1.2 |

---

#### 🔹 LinkedList&lt;E&gt;
> **Type:** Doubly-Linked List | **End Operations:** O(1) | **Since:** Java 1.2

- **Fast insertion/removal at ends**: O(1) for `addFirst()`, `addLast()`, `removeFirst()`
- **Slow random access**: O(n) for `get(index)`
- **Memory overhead**: ~40 bytes per node (vs 4–8 bytes in ArrayList)
- **Cache locality**: Poor (nodes scattered across heap)
- **Recommendation**: Prefer `ArrayDeque` for queue/stack operations

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `addFirst(E e)` | Adds to head | O(1) | 1.2 |
| `addLast(E e)` | Adds to tail | O(1) | 1.2 |
| `getFirst()` | Gets head element | O(1) | 1.2 |
| `getLast()` | Gets tail element | O(1) | 1.2 |
| `removeFirst()` | Removes head | O(1) | 1.2 |
| `removeLast()` | Removes tail | O(1) | 1.2 |
| `push(E e)` | Stack push (addFirst) | O(1) | 1.6 |
| `pop()` | Stack pop (removeFirst) | O(1) | 1.6 |

---

#### 🔹 Vector&lt;E&gt; &amp; Stack&lt;E&gt;
> **Type:** Synchronized Dynamic Array / LIFO Stack | **Legacy:** Java 1.0

- **Thread-safe**: Synchronizes on each method call (high lock contention overhead)
- **Recommendation**: Use `ArrayList` for single-thread, or `ConcurrentLinkedQueue` / `CopyOnWriteArrayList` for multi-thread

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `addElement(E e)` | Vector legacy add | O(1) | 1.0 |
| `push(E item)` | Stack push onto top | O(1) | 1.0 |
| `pop()` | Stack pop from top | O(1) | 1.0 |
| `peek()` | Stack inspect top element | O(1) | 1.0 |

---

### 🎯 1.1.2 Set&lt;E&gt; extends Collection&lt;E&gt;
> **Contract:** Unique elements only — no duplicates allowed based on `equals()`

<details>
<summary><b>Set Methods &amp; Factory Methods</b></summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `Set.of(E...)` | Creates immutable set | O(n) | 9 |
| `Set.copyOf(Collection)` | Immutable copy | O(n) | 10 |

</details>

#### Set Implementations

#### 🔹 HashSet&lt;E&gt;
> **Type:** Hash Table (HashMap backed) | **Complexity:** O(1) average | **Since:** Java 1.2

- **Unordered**: Order is not guaranteed and can change over time
- **Null support**: Permits at most one `null` element
- **Performance**: Constant time O(1) for `add()`, `remove()`, and `contains()`

| Operation | Complexity | Notes |
|-----------|------------|-------|
| `add(E e)` | O(1) avg | O(n) worst case with hash collisions |
| `remove(Object o)` | O(1) avg | |
| `contains(Object o)` | O(1) avg | |
| Iteration | O(capacity + n) | Iterates over entire hash table |

---

#### 🔹 LinkedHashSet&lt;E&gt;
> **Type:** Hash Table + Doubly-Linked List | **Order:** Insertion Order | **Since:** Java 1.4

- **Predictable ordering**: Iterates in exact insertion order
- **Performance**: O(1) operations with slight memory overhead for linked pointers

| Operation | Complexity | Notes |
|-----------|------------|-------|
| `add(E e)` | O(1) | |
| `remove(Object o)` | O(1) | |
| `contains(Object o)` | O(1) | |
| Iteration | O(n) | Iterates via doubly-linked list |

---

#### 🌲 TreeSet&lt;E&gt; (implements NavigableSet&lt;E&gt;)
> **Type:** Red-Black Tree | **Order:** Sorted (Natural / Comparator) | **Since:** Java 1.2

- **Sorted**: Maintains ascending order of elements
- **Complexity**: Guarantees O(log n) time for `add()`, `remove()`, and `contains()`
- **Null disallowed**: Throws `NullPointerException` on `null` in natural ordering

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `first()` / `last()` | Smallest and largest element | O(log n) | 1.2 |
| `lower(E)` / `higher(E)` | Greatest &lt; e / Smallest &gt; e | O(log n) | 6 |
| `floor(E)` / `ceiling(E)` | Greatest &le; e / Smallest &ge; e | O(log n) | 6 |
| `subSet(E from, E to)` | Range view | O(log n) | 1.2 |

---

### 🔄 1.1.3 Queue&lt;E&gt; &amp; Deque&lt;E&gt; extends Collection&lt;E&gt;
> **Contract:** FIFO processing (Queue) and double-ended operations (Deque)

<details>
<summary><b>Queue &amp; Deque Methods</b></summary>

#### Queue Operations
| Throws Exception | Returns Special Value | Description | Complexity |
|------------------|----------------------|-------------|------------|
| `add(E e)` | `offer(E e)` | Insert element | O(1) |
| `remove()` | `poll()` | Remove & return head | O(1) |
| `element()` | `peek()` | Return head (no removal) | O(1) |

#### Deque Operations (Double-Ended Queue)
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `offerFirst(E e) / offerLast(E e)` | Add at ends | O(1) | 1.6 |
| `pollFirst() / pollLast()` | Remove from ends | O(1) | 1.6 |
| `push(E e) / pop()` | Stack operations | O(1) | 1.6 |

</details>

#### Queue Implementations

#### 🔹 ArrayDeque&lt;E&gt;
> **Type:** Circular Resizable Array | **Preferred For:** Queue &amp; Stack | **Since:** Java 1.6

- **Fastest Queue/Stack**: Significantly faster than `LinkedList` (better cache locality, zero node overhead)
- **Unbounded**: Grows as needed
- **Null disallowed**: Throws `NullPointerException` on `null`

---

#### 🌲 PriorityQueue&lt;E&gt;
> **Type:** Binary Heap | **Order:** Priority Order (Min/Max Heap) | **Since:** Java 1.5

- **Priority ordering**: Elements are ordered by natural ordering or custom `Comparator`
- **Head is minimum**: `peek()` and `poll()` return the lowest element in O(1) and O(log n)

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `offer(E e)` | Insert element with priority | O(log n) | 1.5 |
| `poll()` | Remove and return minimum element | O(log n) | 1.5 |
| `peek()` | Inspect minimum element without removing | O(1) | 1.5 |

---

#### 🔒 BlockingQueue&lt;E&gt;
> **Type:** Thread-Safe Queue with Blocking Operations | **Since:** Java 1.5

- **Concurrency primitives**: `put(e)` blocks until space is available; `take()` blocks until an element is present
- **Standard Implementations**: `ArrayBlockingQueue`, `LinkedBlockingQueue`, `SynchronousQueue`

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `put(E e)` | Inserts element, blocks if full | O(1) | 1.5 |
| `take()` | Retrieves element, blocks if empty | O(1) | 1.5 |

---

## Map Interface Tree

### 🗺️ 2. Map&lt;K,V&gt;
> **Contract:** Key-to-value mappings. Keys are unique; lives in a **separate hierarchy** from `Collection`

<details>
<summary><b>Map Methods (CRUD, Bulk, Java 8 Functional)</b></summary>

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

#### 🔹 HashMap&lt;K,V&gt;
> **Type:** Hash Table with Treeification | **Complexity:** O(1) average | **Since:** Java 1.2

- **Treeification (Java 8+)**: Bucket turns from LinkedList to Red-Black tree when entries &gt; 8 and capacity &ge; 64
- **Null support**: Allows one `null` key and multiple `null` values
- **Load factor**: Default 0.75 (resizes capacity 2× when 75% full)

---

#### 🔹 LinkedHashMap&lt;K,V&gt;
> **Type:** Hash Table + Linked List | **Order:** Insertion or Access Order | **Since:** Java 1.4

- **Order preservation**: Maintains double-linked list running through all entries
- **LRU Cache**: Supports access-order mode to easily implement LRU cache via `removeEldestEntry()`

---

#### 🌲 TreeMap&lt;K,V&gt; (implements NavigableMap&lt;K,V&gt;)
> **Type:** Red-Black Tree | **Order:** Sorted by Key | **Since:** Java 1.2

- **Key sorting**: Sorted according to the natural ordering of keys or custom `Comparator`
- **Complexity**: Guarantees O(log n) time for `get()`, `put()`, `remove()`, and `containsKey()`

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `firstKey()` / `lastKey()` | Smallest and largest key | O(log n) | 1.2 |
| `floorKey()` / `ceilingKey()` | Nearest key queries | O(log n) | 6 |
| `subMap(K from, K to)` | Range submap view | O(log n) | 1.2 |

---

#### 🔒 ConcurrentHashMap&lt;K,V&gt;
> **Type:** Concurrent Hash Table | **Thread-Safe:** CAS + Synchronized Buckets | **Since:** Java 1.5

- **Lock-free reads**: Read operations (`get()`) are completely non-blocking
- **Striped writes**: Locks only individual bucket head nodes during writes, allowing high concurrent throughput
- **Null disallowed**: Disallows both `null` keys and `null` values

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `putIfAbsent(K, V)` | Atomic conditional insert | O(1) | 1.5 |
| `replace(K, oldVal, newVal)` | Atomic conditional update | O(1) | 1.5 |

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
