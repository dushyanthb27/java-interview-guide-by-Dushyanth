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
| `add(E e)`<br>`boolean ok = col.add("Item");` | Adds element to collection | O(1) avg | 1.2 |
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
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 List Methods &amp; Java 21 Sequenced API</summary>

| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `get(int index)`<br>`String item = list.get(0);` | Gets element at index | O(1) ArrayList, O(n) LinkedList | 1.2 |
| `set(int index, E e)`<br>`list.set(0, "New");` | Replaces element at index | O(1) | 1.2 |
| `add(int index, E e)`<br>`list.add(0, "First");` | Inserts at index | O(n) | 1.2 |
| `subList(from, to)`<br>`List<E> sub = list.subList(1, 3);` | Range view (not copy!) | O(1) | 1.2 |
| `getFirst()` / `getLast()`<br>`String first = list.getFirst();` | Gets first/last element | O(1) | 21 |
| `reversed()`<br>`List<E> rev = list.reversed();` | Returns reversed view | O(1) | 21 |

</details>

<details open style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📂 Concrete Implementations</summary>

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 ArrayList&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Dynamic Resizable Array)</span></summary>

> **Internal Mechanism:** Contiguous array buffer with `1.5×` capacity expansion (`newCapacity = oldCapacity + (oldCapacity >> 1)`). Implements `RandomAccess`, `Cloneable`, `Serializable`.

```java
// Example Usage
List<String> list = new ArrayList<>();
list.add("Apple");              // O(1) amortized append
list.add(0, "First");           // O(n) shift right
String item = list.get(1);      // O(1) instant index access
list.remove(0);                 // O(n) shift left
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `get(int index)` | `list.get(2)` | Direct positional read via array indexing | **O(1)** | 1.2 |
| `set(int index, E)` | `list.set(1, "Updated")` | Replaces value at specific slot | **O(1)** | 1.2 |
| `add(E e)` | `list.add("Item")` | Appends to tail (resizes when full) | **O(1)** amortized | 1.2 |
| `add(int index, E)` | `list.add(0, "Head")` | Inserts and shifts subsequent elements | **O(n)** | 1.2 |
| `remove(int index)` | `list.remove(3)` | Removes and left-shifts remainder | **O(n)** | 1.2 |
| `ensureCapacity(int)` | `((ArrayList<?>)list).ensureCapacity(100)` | Pre-allocates backing array capacity | **O(n)** | 1.2 |
| `trimToSize()` | `((ArrayList<?>)list).trimToSize()` | Trims backing buffer to current size | **O(n)** | 1.2 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 LinkedList&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Doubly-Linked List)</span></summary>

> **Internal Mechanism:** Sequence of `Node<E>` objects with `item`, `next`, and `prev` pointers. Implements `List<E>`, `Deque<E>`. High memory overhead (~40 bytes/node).

```java
// Example Usage
LinkedList<String> linked = new LinkedList<>();
linked.addFirst("Head");        // O(1) pointer updates
linked.addLast("Tail");         // O(1) pointer updates
String first = linked.getFirst(); // O(1)
String atIndex = linked.get(5); // O(n) sequential traversal
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `addFirst(E)` / `addLast(E)` | `linked.addFirst("A")` | Inserts node at list head/tail | **O(1)** | 1.2 |
| `removeFirst()` / `removeLast()` | `linked.removeFirst()` | Detaches head/tail node | **O(1)** | 1.2 |
| `getFirst()` / `getLast()` | `linked.getFirst()` | Reads head/tail element directly | **O(1)** | 1.2 |
| `get(int index)` | `linked.get(4)` | Traverses nodes from nearest end (index < size/2) | **O(n)** | 1.2 |
| `push(E)` / `pop()` | `linked.push("Item"); linked.pop();` | LIFO Stack operations | **O(1)** | 1.6 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 Vector&lt;E&gt; &amp; Stack&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Legacy Synchronized List &amp; LIFO)</span></summary>

> **Internal Mechanism:** Thread-safe dynamic array where all public methods are synchronized with method-level monitor locks. `Stack` extends `Vector`.

```java
// Example Usage
Stack<String> stack = new Stack<>();
stack.push("Bottom");          // O(1) synchronized
stack.push("Top");             // O(1) synchronized
String popped = stack.pop();    // O(1) removes and returns "Top"
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `addElement(E e)` | `vector.addElement("A")` | Synchronized legacy append | **O(1)** amortized | 1.0 |
| `push(E item)` | `stack.push("Task")` | Pushes element onto top of stack | **O(1)** | 1.0 |
| `pop()` | `stack.pop()` | Removes and returns object at top of stack | **O(1)** | 1.0 |
| `peek()` | `stack.peek()` | Inspects top element without removing | **O(1)** | 1.0 |
| `search(Object o)` | `stack.search("Task")` | 1-based distance from top of stack | **O(n)** | 1.0 |

</details>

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

<details open style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📂 Concrete Implementations</summary>

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 HashSet&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Hash Table)</span></summary>

> **Internal Mechanism:** Backed internally by a `HashMap<E, Object>` where the value is a shared dummy `PRESENT` constant. Does not preserve order.

```java
// Example Usage
Set<String> set = new HashSet<>();
set.add("Java");                // O(1) avg
boolean exists = set.contains("Java"); // O(1) avg
set.remove("Java");             // O(1) avg
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `add(E e)` | `set.add("A")` | Inserts element if absent | **O(1)** avg | 1.2 |
| `contains(Object o)` | `set.contains("A")` | Checks hash bucket for element | **O(1)** avg | 1.2 |
| `remove(Object o)` | `set.remove("A")` | Removes element via hash key lookup | **O(1)** avg | 1.2 |
| `clear()` | `set.clear()` | Empties all buckets | **O(n)** | 1.2 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 LinkedHashSet&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Insertion-Ordered Set)</span></summary>

> **Internal Mechanism:** Backed by `LinkedHashMap`. Maintains a doubly-linked list across hash table buckets to guarantee deterministic insertion order iteration.

```java
// Example Usage
Set<String> orderedSet = new LinkedHashSet<>();
orderedSet.add("First");
orderedSet.add("Second");
for (String s : orderedSet) { ... } // Guaranteed: First, Second
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `add(E e)` | `orderedSet.add("New")` | Adds entry and appends node to tail of linked chain | **O(1)** | 1.4 |
| `contains(Object o)` | `orderedSet.contains("A")` | Hash table lookup | **O(1)** | 1.4 |
| Iteration | `orderedSet.forEach(...)` | Traversing nodes in exact insertion order | **O(n)** | 1.4 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 TreeSet&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Navigable Red-Black Tree)</span></summary>

> **Internal Mechanism:** Backed by `TreeMap`. Elements are kept in natural sorted order or customized by `Comparator`. Rejects `null` in natural ordering.

```java
// Example Usage
NavigableSet<Integer> sorted = new TreeSet<>();
sorted.add(20); sorted.add(5); sorted.add(15);
int min = sorted.first();       // 5
Integer ceil = sorted.ceiling(10); // 15
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `add(E e)` / `remove(Object)`| `sorted.add(10)` | Inserts/removes and rebalances Red-Black tree | **O(log n)** | 1.2 |
| `first()` / `last()` | `sorted.first()` | Returns smallest / largest element | **O(log n)** | 1.2 |
| `floor(E)` / `ceiling(E)` | `sorted.ceiling(12)` | Greatest &le; e / Smallest &ge; e | **O(log n)** | 1.6 |
| `lower(E)` / `higher(E)` | `sorted.lower(15)` | Greatest &lt; e / Smallest &gt; e | **O(log n)** | 1.6 |
| `subSet(from, to)` | `sorted.subSet(5, 20)` | Range view of elements between from and to | **O(log n)** | 1.2 |

</details>

</div>

</details>

</div>
</details>

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📁 1.1.3 Queue&lt;E&gt; / Deque&lt;E&gt; extends Collection&lt;E&gt; <span style="font-weight: normal; color: #6a737d; font-size: 0.85rem;">(FIFO &amp; Double-Ended)</span></summary>

> **Contract:** Designed for holding elements prior to processing (FIFO or LIFO).

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 Queue &amp; Deque Methods</summary>

| Method & Example | Description | Complexity | Since |
|------------------|-------------|------------|-------|
| `offer(E e)` / `poll()`<br>`queue.offer("Task"); String t = queue.poll();` | Insert / Remove head | O(1) | 1.5 |
| `peek()`<br>`String next = queue.peek();` | Inspect head | O(1) | 1.5 |
| `offerFirst()` / `offerLast()`<br>`deque.offerFirst("Head");` | Double-ended insertion | O(1) | 1.6 |

</details>

<details open style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📂 Concrete Implementations</summary>

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 ArrayDeque&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Circular Resizable Array)</span></summary>

> **Internal Mechanism:** Circular array buffer with head and tail pointers. Zero node allocations. Faster than `LinkedList` as both Queue and Stack.

```java
// Example Usage
Deque<String> queue = new ArrayDeque<>();
queue.offerLast("Job 1");       // O(1) insert at tail
queue.offerLast("Job 2");       // O(1)
String nextJob = queue.pollFirst(); // O(1) remove from head
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `offerFirst(E)` / `offerLast(E)` | `queue.offerLast("A")` | Appends or prepends to circular buffer | **O(1)** | 1.6 |
| `pollFirst()` / `pollLast()` | `queue.pollFirst()` | Removes element from head or tail | **O(1)** | 1.6 |
| `peekFirst()` / `peekLast()` | `queue.peekFirst()` | Inspects head or tail without removal | **O(1)** | 1.6 |
| `push(E)` / `pop()` | `queue.push("X"); queue.pop();` | High-performance LIFO Stack operations | **O(1)** | 1.6 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 PriorityQueue&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Binary Min/Max Heap)</span></summary>

> **Internal Mechanism:** Array-backed binary heap. Smallest element (or according to `Comparator`) is continuously kept at root (`queue[0]`).

```java
// Example Usage
Queue<Integer> pq = new PriorityQueue<>();
pq.offer(50); pq.offer(10); pq.offer(30);
int minVal = pq.poll();         // Returns 10 in O(log n)
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `offer(E e)` | `pq.offer(25)` | Inserts element and sifts up binary heap | **O(log n)** | 1.5 |
| `poll()` | `pq.poll()` | Removes root (minimum) and sifts down | **O(log n)** | 1.5 |
| `peek()` | `pq.peek()` | Inspects root element at index 0 | **O(1)** | 1.5 |
| `remove(Object o)` | `pq.remove(30)` | Locates and removes arbitrary element | **O(n)** | 1.5 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 BlockingQueue&lt;E&gt; <span style="font-weight: normal; color: #6a737d;">(Thread-Safe Blocking Queues)</span></summary>

> **Internal Mechanism:** Thread-safe implementations (`ArrayBlockingQueue`, `LinkedBlockingQueue`) utilizing `ReentrantLock` and condition variables (`notEmpty`, `notFull`).

```java
// Example Usage
BlockingQueue<String> bq = new ArrayBlockingQueue<>(10);
bq.put("Message");              // Blocks thread if buffer is full
String item = bq.take();        // Blocks thread if buffer is empty
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `put(E e)` | `bq.put("Task")` | Inserts element, waiting if queue is full | **O(1)** | 1.5 |
| `take()` | `bq.take()` | Retrieves and removes head, waiting if empty | **O(1)** | 1.5 |
| `offer(E, timeout, unit)` | `bq.offer("T", 2, TimeUnit.SECONDS)` | Inserts element waiting up to timeout | **O(1)** | 1.5 |
| `poll(timeout, unit)` | `bq.poll(2, TimeUnit.SECONDS)` | Retrieves head waiting up to timeout | **O(1)** | 1.5 |

</details>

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

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #6f42c1; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📖 Map Methods (CRUD, Bulk, Java 8 Functional)</summary>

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

<details open style="border-left: 3px solid #28a745; padding-left: 16px;">
<summary style="font-size: 1.05rem; font-weight: bold; cursor: pointer; padding: 6px 0;">📂 Concrete Implementations</summary>

<div style="margin-left: 20px; margin-top: 12px; display: flex; flex-direction: column; gap: 12px;">

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 HashMap&lt;K,V&gt; <span style="font-weight: normal; color: #6a737d;">(Hash Table with Treeification)</span></summary>

> **Internal Mechanism:** Array of `Node<K,V>` buckets. Transitions bucket from linked list to Red-Black Tree (`TreeNode`) when chain length &ge; 8 and capacity &ge; 64. Resizes 2× when capacity &times; 0.75 is reached.

```java
// Example Usage
Map<String, Integer> map = new HashMap<>();
map.put("Apple", 5);            // O(1) avg
int count = map.get("Apple");   // O(1) avg
map.computeIfAbsent("Banana", k -> 10); // O(1)
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `put(K key, V val)` | `map.put("A", 1)` | Inserts or updates key mapping | **O(1)** avg, O(n) worst | 1.2 |
| `get(Object key)` | `map.get("A")` | Locates bucket and fetches value | **O(1)** avg | 1.2 |
| `containsKey(key)` | `map.containsKey("A")` | Validates key existence via hash code | **O(1)** avg | 1.2 |
| `remove(key)` | `map.remove("A")` | Removes mapping from bucket | **O(1)** avg | 1.2 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 LinkedHashMap&lt;K,V&gt; <span style="font-weight: normal; color: #6a737d;">(Hash Table + Doubly-Linked List)</span></summary>

> **Internal Mechanism:** Extends `HashMap` with a doubly-linked list through entries. Supports both insertion-order and access-order (frequently used for LRU caches).

```java
// Example Usage: LRU Cache
Map<String, String> lruCache = new LinkedHashMap<>(16, 0.75f, true) {
    @Override
    protected boolean removeEldestEntry(Map.Entry<String, String> eldest) {
        return size() > 3; // Evict eldest entry when size exceeds 3
    }
};
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `put(K, V)` / `get(K)` | `lruCache.put("k", "v")` | Standard hash operation + shifts node to tail if access-order | **O(1)** | 1.4 |
| `removeEldestEntry()` | `protected boolean removeEldestEntry(...)` | Override point for custom LRU eviction policies | **O(1)** | 1.4 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 TreeMap&lt;K,V&gt; <span style="font-weight: normal; color: #6a737d;">(Sorted NavigableMap / Red-Black Tree)</span></summary>

> **Internal Mechanism:** Self-balancing Red-Black binary search tree. Keys are ordered naturally or via custom `Comparator`.

```java
// Example Usage
NavigableMap<String, Integer> tree = new TreeMap<>();
tree.put("Beta", 2); tree.put("Alpha", 1);
String first = tree.firstKey(); // "Alpha"
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `put(K, V)` / `get(K)` | `tree.put("K", 10)` | Binary search tree insertion/traversal | **O(log n)** | 1.2 |
| `firstKey()` / `lastKey()` | `tree.firstKey()` | Returns lowest / highest key in map | **O(log n)** | 1.2 |
| `floorKey()` / `ceilingKey()` | `tree.floorKey("B")` | Greatest key &le; k / Smallest key &ge; k | **O(log n)** | 1.6 |
| `subMap(from, to)` | `tree.subMap("A", "C")` | Returns key-range view | **O(log n)** | 1.2 |

</details>

<details style="border-left: 3px solid #0366d6; padding-left: 16px;">
<summary style="font-size: 0.95rem; font-weight: bold; cursor: pointer; padding: 4px 0;">🔹 ConcurrentHashMap&lt;K,V&gt; <span style="font-weight: normal; color: #6a737d;">(Thread-Safe Concurrent Map)</span></summary>

> **Internal Mechanism:** Non-blocking volatile reads (`get()`). Writes synchronize only on the individual bucket's first node using CAS (Compare-And-Swap) and lightweight synchronized blocks. Rejects `null` keys/values.

```java
// Example Usage
ConcurrentMap<String, Integer> cmap = new ConcurrentHashMap<>();
cmap.put("Counter", 1);         // Lock-striped concurrent write
int count = cmap.get("Counter"); // Completely lock-free read
cmap.computeIfPresent("Counter", (k, v) -> v + 1); // Atomic update
```

| Method / Operation | Code Example | Description | Complexity | Since |
|--------------------|--------------|-------------|------------|-------|
| `get(Object key)` | `cmap.get("Counter")` | Completely lock-free volatile bucket read | **O(1)** | 1.5 |
| `put(K, V)` | `cmap.put("A", 1)` | CAS node insertion or bucket-level lock | **O(1)** | 1.5 |
| `putIfAbsent(K, V)` | `cmap.putIfAbsent("A", 1)` | Atomic conditional insertion | **O(1)** | 1.5 |
| `replace(K, old, new)` | `cmap.replace("A", 1, 2)` | Atomic conditional CAS replacement | **O(1)** | 1.5 |

</details>

</div>

</details>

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
