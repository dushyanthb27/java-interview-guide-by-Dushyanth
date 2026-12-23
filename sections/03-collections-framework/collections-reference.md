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

```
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
<details style="margin-left: 20px; border-left: 3px solid #0366d6; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 18px; font-weight: bold; cursor: pointer; padding: 6px 0;">Root Interface (Enables for-each loops)</summary>

<details style="margin-left: 20px; border-left: 3px solid #58a6ff; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0;">Iterable Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `iterator()` | Returns iterator over elements | O(1) | 1.2 |
| `forEach(Consumer action)` | Performs action for each element | O(n) | 8 |
| `spliterator()` | Creates Spliterator for parallel processing | O(1) | 8 |

</details>

---

### 📦 1.1 Collection&lt;E&gt; extends Iterable&lt;T&gt;
<details style="margin-left: 20px; border-left: 3px solid #28a745; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 18px; font-weight: bold; cursor: pointer; padding: 6px 0;">Base Interface for Single-Element Collections</summary>

<details style="margin-left: 20px; border-left: 3px solid #85e89d; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0;">Collection Methods</summary>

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

#### Sub-interfaces of Collection&lt;E&gt;

<div style="margin-left: 20px; border-left: 3px solid #f9826c; padding-left: 16px; margin-top: 12px;">

##### 🎯 1.1.1 List&lt;E&gt; extends Collection&lt;E&gt;
<details style="margin-left: 20px; border-left: 3px solid #ffa29c; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Ordered Sequence with Positional Access</summary>

<details style="margin-left: 20px; border-left: 3px solid #db6d28; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0;">List Methods</summary>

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

###### List Implementations
<details style="margin-left: 20px; border-left: 3px solid #e36209; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Concrete Classes (ArrayList, LinkedList, Vector, Stack)</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 ArrayList&lt;E&gt;** *(Resizable array implementation - O(1) random access)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">ArrayList-Specific Methods & Info</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `ensureCapacity(int min)` | Pre-allocates array capacity | O(n) | 1.2 |
| `trimToSize()` | Reduces capacity to current size | O(n) | 1.2 |

**Key Characteristics:**
- ✅ **Fast random access**: O(1) for `get(index)`
- ✅ **Fast append**: O(1) amortized for `add(element)`
- ❌ **Slow insertion/deletion**: O(n) for `add(0, element)` or `remove(0)`
- 📊 **Growth strategy**: 1.5x capacity increase when full
- 💾 **Memory**: Compact, only stores references + unused capacity
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 LinkedList&lt;E&gt;** *(Doubly-linked list - O(1) operations at both ends)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">LinkedList-Specific Methods & Info</summary>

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

**Key Characteristics:**
- ✅ **Fast insertion/removal at ends**: O(1)
- ❌ **Slow random access**: O(n) for `get(index)`
- ❌ **High memory overhead**: ~40 bytes per Node (vs 4-8 for ArrayList)
- ❌ **Poor cache locality**: Scattered memory layout
- 💡 **Use case**: Rare! Prefer `ArrayDeque` for queue/stack operations
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 Vector&lt;E&gt;** *(Legacy Synchronized Resizable Array)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">Vector-Specific Methods & Info</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `addElement(E e)` | Legacy add method | O(1) | 1.0 |
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 Stack&lt;E&gt;** *(Legacy LIFO Stack extending Vector)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">Stack-Specific Methods & Info</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `push(E item)` | Pushes onto stack | O(1) | 1.0 |
| `pop()` | Pops from stack | O(1) | 1.0 |
| `peek()` | Inspects top | O(1) | 1.0 |
</details>

</details>

</details>

</details>

##### 🎯 1.1.2 Set&lt;E&gt; extends Collection&lt;E&gt;
<details style="margin-left: 20px; border-left: 3px solid #ffa29c; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Collection with Unique Elements (No Duplicates)</summary>

<details style="margin-left: 20px; border-left: 3px solid #db6d28; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0;">Set Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `Set.of(E...)` | Creates immutable set | O(n) | 9 |
| `Set.copyOf(Collection)` | Immutable copy | O(n) | 10 |

**Contract**: No duplicate elements allowed (based on `equals()`)
</details>

###### Set Implementations
<details style="margin-left: 20px; border-left: 3px solid #e36209; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Concrete Classes (HashSet, LinkedHashSet, TreeSet)</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 HashSet&lt;E&gt;** *(Backed by HashMap - unordered, O(1) operations)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">HashSet Characteristics</summary>

| Operation | Complexity | Notes |
|-----------|------------|-------|
| `add(E e)` | O(1) avg | O(n) worst case (all collisions) |
| `remove(Object o)` | O(1) avg | |
| `contains(Object o)` | O(1) avg | |
| Iteration | O(capacity + n) | Iterates over entire hash table |
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 LinkedHashSet&lt;E&gt;** *(Maintains insertion order via doubly-linked list)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">LinkedHashSet Characteristics</summary>

| Operation | Complexity | Notes |
|-----------|------------|-------|
| `add(E e)` | O(1) | |
| `remove(Object o)` | O(1) | |
| `contains(Object o)` | O(1) | |
| Iteration | O(n) | Predictable insertion order |
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🌲 TreeSet&lt;E&gt; implements NavigableSet&lt;E&gt;** *(Red-Black tree - sorted order)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">TreeSet & NavigableSet Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `first()` / `last()` | Returns smallest/largest element | O(log n) | 1.2 |
| `lower(E)` / `higher(E)` | Greatest < e / Smallest > e | O(log n) | 6 |
| `floor(E)` / `ceiling(E)` | Greatest <= e / Smallest >= e | O(log n) | 6 |
| `subSet(E, E)` | Range view | O(log n) | 1.2 |
</details>

</details>

</details>

</details>

##### 🔄 1.1.3 Queue&lt;E&gt; & Deque&lt;E&gt; extends Collection&lt;E&gt;
<details style="margin-left: 20px; border-left: 3px solid #ffa29c; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">FIFO Collection & Double-Ended Queue</summary>

<details style="margin-left: 20px; border-left: 3px solid #db6d28; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0;">Queue & Deque Methods</summary>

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

###### Queue Implementations
<details style="margin-left: 20px; border-left: 3px solid #e36209; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Concrete Classes (ArrayDeque, PriorityQueue, BlockingQueue)</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 ArrayDeque&lt;E&gt;** *(Resizable circular array - Preferred Queue/Stack)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">ArrayDeque Characteristics</summary>
- ✅ Faster than LinkedList (better cache locality)
- ✅ Preferred for Stack/Queue
- ❌ No null elements allowed
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🌲 PriorityQueue&lt;E&gt;** *(Binary min/max heap - priority-ordered)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">PriorityQueue Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `offer(E e)` | Insert with priority | O(log n) | 1.5 |
| `poll()` | Remove min/max element | O(log n) | 1.5 |
| `peek()` | View min/max element | O(1) | 1.5 |
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔒 BlockingQueue&lt;E&gt;** *(Thread-safe queue with blocking put/take)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">BlockingQueue Methods & Implementations</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `put(E e)` | Blocks if full | O(1) | 1.5 |
| `take()` | Blocks if empty | O(1) | 1.5 |

**Implementations:** `ArrayBlockingQueue`, `LinkedBlockingQueue`, `SynchronousQueue`
</details>

</details>

</details>

</details>

</div>

</details>

</details>

---

## Map Interface Tree

### 🗺️ 2. Map&lt;K,V&gt;
<details style="margin-left: 20px; border-left: 3px solid #e36209; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 18px; font-weight: bold; cursor: pointer; padding: 6px 0;">Separate Hierarchy (Key-Value Pairs)</summary>

<details style="margin-left: 20px; border-left: 3px solid #f66a0a; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">Map Methods</summary>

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

###### Map Implementations
<details style="margin-left: 20px; border-left: 3px solid #b08800; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Concrete Classes (HashMap, LinkedHashMap, TreeMap, ConcurrentHashMap)</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 HashMap&lt;K,V&gt;** *(Hash table with treeification - unordered, O(1))*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">HashMap Internals & Characteristics</summary>
- Treeifies to Red-Black tree when bucket > 8 entries (Java 8+)
- Allows one null key and multiple null values
- Load factor: 0.75 (resizes when 75% full)
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 LinkedHashMap&lt;K,V&gt;** *(Maintains insertion or access order)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">LinkedHashMap & LRU Cache</summary>
- Supports access-order mode for LRU cache (`removeEldestEntry()`)
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🌲 TreeMap&lt;K,V&gt; implements NavigableMap&lt;K,V&gt;** *(Red-Black tree, sorted by keys)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">TreeMap Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `firstKey()` / `lastKey()` | Smallest/largest key | O(log n) | 1.2 |
| `floorKey()` / `ceilingKey()` | Nearest key queries | O(log n) | 6 |
| `subMap(K, K)` | Range view | O(log n) | 1.2 |
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔒 ConcurrentHashMap&lt;K,V&gt;** *(Thread-safe with lock-free reads & CAS writes)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">ConcurrentHashMap Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `putIfAbsent(K, V)` | Atomic conditional put | O(1) | 1.5 |
| `replace(K, oldV, newV)` | Atomic conditional replace | O(1) | 1.5 |
</details>

</details>

</details>

</details>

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

- [Interactive Collections Hierarchy Mind Map](./collections-mindmap.html) - Visual interactive tree
- [Collection Performance Comparison](./18-collection-performance.md) - Detailed benchmarks
- [Thread-Safe Collections](./19-thread-safe-collections.md) - Concurrent collections guide

---

[← Back to Collections Framework](./README.md) | [Home](../../README.md)
  | `floor(E)` / `ceiling(E)` | Greatest <= e / Smallest >= e | O(log n) | 6 |
  | `subSet(E, E)` | Range view | O(log n) | 1.2 |
  </details>

</details>

</details>

##### 🔄 1.1.3 Queue&lt;E&gt; & Deque&lt;E&gt; extends Collection&lt;E&gt;
<details open style="margin-left: 20px; border-left: 3px solid #ffa29c; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">FIFO Collection & Double-Ended Queue</summary>

<details style="margin-left: 20px; border-left: 3px solid #db6d28; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0;">Queue & Deque Methods</summary>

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

###### Queue Implementations
<details open style="margin-left: 20px; border-left: 3px solid #e36209; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Concrete Classes (ArrayDeque, PriorityQueue, BlockingQueue)</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 ArrayDeque&lt;E&gt;** *(Resizable circular array - Preferred Queue/Stack)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">ArrayDeque Characteristics</summary>
- ✅ Faster than LinkedList (better cache locality)
- ✅ Preferred for Stack/Queue
- ❌ No null elements allowed
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🌲 PriorityQueue&lt;E&gt;** *(Binary min/max heap - priority-ordered)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">PriorityQueue Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `offer(E e)` | Insert with priority | O(log n) | 1.5 |
| `poll()` | Remove min/max element | O(log n) | 1.5 |
| `peek()` | View min/max element | O(1) | 1.5 |
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔒 BlockingQueue&lt;E&gt;** *(Thread-safe queue with blocking put/take)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">BlockingQueue Methods & Implementations</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `put(E e)` | Blocks if full | O(1) | 1.5 |
| `take()` | Blocks if empty | O(1) | 1.5 |

**Implementations:** `ArrayBlockingQueue`, `LinkedBlockingQueue`, `SynchronousQueue`
</details>

</details>

</details>

</details>

</div>

</details>

</details>

---

## Map Interface Tree

### 🗺️ 2. Map&lt;K,V&gt;
<details open style="margin-left: 20px; border-left: 3px solid #e36209; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 18px; font-weight: bold; cursor: pointer; padding: 6px 0;">Separate Hierarchy (Key-Value Pairs)</summary>

<details style="margin-left: 20px; border-left: 3px solid #f66a0a; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">Map Methods</summary>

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

###### Map Implementations
<details open style="margin-left: 20px; border-left: 3px solid #b08800; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0;">Concrete Classes (HashMap, LinkedHashMap, TreeMap, ConcurrentHashMap)</summary>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 HashMap&lt;K,V&gt;** *(Hash table with treeification - unordered, O(1))*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">HashMap Internals & Characteristics</summary>
- Treeifies to Red-Black tree when bucket > 8 entries (Java 8+)
- Allows one null key and multiple null values
- Load factor: 0.75 (resizes when 75% full)
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔹 LinkedHashMap&lt;K,V&gt;** *(Maintains insertion or access order)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">LinkedHashMap & LRU Cache</summary>
- Supports access-order mode for LRU cache (`removeEldestEntry()`)
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🌲 TreeMap&lt;K,V&gt; implements NavigableMap&lt;K,V&gt;** *(Red-Black tree, sorted by keys)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">TreeMap Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `firstKey()` / `lastKey()` | Smallest/largest key | O(log n) | 1.2 |
| `floorKey()` / `ceilingKey()` | Nearest key queries | O(log n) | 6 |
| `subMap(K, K)` | Range view | O(log n) | 1.2 |
</details>

</details>

<details style="margin-left: 20px; border-left: 3px solid #ff7b72; padding-left: 16px; margin-top: 8px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 6px 0;">**🔒 ConcurrentHashMap&lt;K,V&gt;** *(Thread-safe with lock-free reads & CAS writes)*</summary>

<details style="margin-left: 20px; border-left: 3px solid #ffd33d; padding-left: 16px; margin-top: 6px;">
<summary style="font-size: 15px; font-weight: bold; cursor: pointer; padding: 4px 0;">ConcurrentHashMap Methods</summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `putIfAbsent(K, V)` | Atomic conditional put | O(1) | 1.5 |
| `replace(K, oldV, newV)` | Atomic conditional replace | O(1) | 1.5 |
</details>

</details>

</details>

</details>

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

- [Interactive Collections Hierarchy Mind Map](./collections-mindmap.html) - Visual interactive tree
- [Collection Performance Comparison](./18-collection-performance.md) - Detailed benchmarks
- [Thread-Safe Collections](./19-thread-safe-collections.md) - Concurrent collections guide

---

[← Back to Collections Framework](./README.md) | [Home](../../README.md)