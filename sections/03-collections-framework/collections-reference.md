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

### 🌳 Iterable<T>
**Root interface enabling for-each loops**

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `iterator()` | Returns iterator over elements | O(1) | 1.2 |
| `forEach(Consumer action)` | Performs action for each element | O(n) | 8 |
| `spliterator()` | Creates Spliterator for parallel processing | O(1) | 8 |

---

### 📦 Collection<E> extends Iterable<E>
**Base interface for all single-element collections**

<details>
<summary><b>📋 Core Methods (16 methods)</b></summary>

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

### 📋 List<E> extends Collection<E>
**Ordered sequence with positional access and duplicates allowed**

```
List Interface
├── ArrayList<E> (Resizable Array)
├── LinkedList<E> (Doubly-Linked List)
└── Vector<E> (Legacy Synchronized)
    └── Stack<E> (Legacy LIFO)
```

<details>
<summary><b>📋 List-Specific Methods (17 methods)</b></summary>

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

---

#### 🔹 ArrayList<E>
**Resizable array implementation - O(1) random access**

<details>
<summary><b>ArrayList-Specific Methods</b></summary>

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

---

#### 🔹 LinkedList<E>
**Doubly-linked list - O(1) operations at both ends**

<details>
<summary><b>LinkedList-Specific Methods (Deque)</b></summary>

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

---

### 🎯 Set<E> extends Collection<E>
**Collection with unique elements (no duplicates based on equals/hashCode)**

```
Set Interface
├── HashSet<E> (Hash Table, Unordered)
│   └── LinkedHashSet<E> (Insertion Order)
└── TreeSet<E> (Red-Black Tree, Sorted)
```

<details>
<summary><b>📋 Set Methods (Inherits Collection + Factory Methods)</b></summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `Set.of(E...)` | Creates immutable set | O(n) | 9 |
| `Set.copyOf(Collection)` | Immutable copy | O(n) | 10 |

**Contract**: No duplicate elements allowed (based on `equals()`)

</details>

---

#### 🔹 HashSet<E>
**Backed by HashMap - unordered, O(1) operations**

<details>
<summary><b>HashSet Characteristics</b></summary>

| Operation | Complexity | Notes |
|-----------|------------|-------|
| `add(E e)` | O(1) avg | O(n) worst case (all collisions) |
| `remove(Object o)` | O(1) avg | |
| `contains(Object o)` | O(1) avg | |
| Iteration | O(capacity + n) | Iterates over entire hash table |

**Key Points:**
- ✅ **Fast operations**: O(1) average for add/remove/contains
- ❌ **No ordering**: Iteration order is unpredictable
- ✅ **Allows one null** element
- 🔑 **Requires proper**: `hashCode()` and `equals()` implementation

</details>

---

#### 🔹 LinkedHashSet<E>
**Maintains insertion order via doubly-linked list**

<details>
<summary><b>LinkedHashSet Characteristics</b></summary>

| Operation | Complexity | Notes |
|-----------|------------|-------|
| `add(E e)` | O(1) | |
| `remove(Object o)` | O(1) | |
| `contains(Object o)` | O(1) | |
| Iteration | O(n) | Predictable insertion order |

**Key Points:**
- ✅ **Maintains insertion order**: Predictable iteration
- ✅ **Fast operations**: O(1) like HashSet
- 💾 **Slightly more memory**: Extra pointers for ordering
- 💡 **Use case**: Remove duplicates while preserving order

</details>

---

#### 🌲 TreeSet<E> implements NavigableSet<E>
**Red-Black tree - sorted order, O(log n) operations**

<details>
<summary><b>📋 TreeSet & NavigableSet Methods</b></summary>

#### Basic Sorted Set Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `first()` | Returns smallest element | O(log n) | 1.2 |
| `last()` | Returns largest element | O(log n) | 1.2 |

#### NavigableSet Methods (Java 6+)
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `lower(E e)` | Greatest element < e | O(log n) | 6 |
| `floor(E e)` | Greatest element ≤ e | O(log n) | 6 |
| `ceiling(E e)` | Smallest element ≥ e | O(log n) | 6 |
| `higher(E e)` | Smallest element > e | O(log n) | 6 |
| `pollFirst()` | Removes & returns first | O(log n) | 6 |
| `pollLast()` | Removes & returns last | O(log n) | 6 |

#### Range Views
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `subSet(E from, E to)` | Range [from, to) | O(log n) | 1.2 |
| `headSet(E to)` | Elements < to | O(log n) | 1.2 |
| `tailSet(E from)` | Elements ≥ from | O(log n) | 1.2 |
| `descendingSet()` | Reversed view | O(1) | 6 |
| `descendingIterator()` | Reverse iterator | O(1) | 6 |

**Key Points:**
- ✅ **Sorted order**: Natural ordering or custom Comparator
- ✅ **Range queries**: Efficient subSet/headSet/tailSet
- ❌ **Slower operations**: O(log n) vs O(1) for HashSet
- ❌ **No null elements**: Unless using null-safe Comparator
- 🔑 **Uses Comparable/Comparator**: Not hashCode/equals!

</details>

---

### 🔄 Queue<E> & Deque<E> extends Collection<E>
**FIFO collection with special operations**

```
Queue/Deque Interface
├── ArrayDeque<E> (Circular Array - Preferred!)
├── LinkedList<E> (Also implements List)
├── PriorityQueue<E> (Binary Heap)
└── BlockingQueue<E> (Thread-Safe)
    ├── ArrayBlockingQueue<E>
    ├── LinkedBlockingQueue<E>
    └── SynchronousQueue<E>
```

<details>
<summary><b>📋 Queue Methods (Two Forms: Exception vs Return Value)</b></summary>

#### Queue Operations
| Throws Exception | Returns Special Value | Description | Complexity |
|------------------|----------------------|-------------|------------|
| `add(E e)` | `offer(E e)` | Insert element | O(1) |
| `remove()` | `poll()` | Remove & return head | O(1) |
| `element()` | `peek()` | Return head (no removal) | O(1) |

**💡 Prefer**: `offer/poll/peek` (return special values) over `add/remove/element` (throw exceptions)

</details>

<details>
<summary><b>📋 Deque Methods (Double-Ended Queue)</b></summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `addFirst(E e)` | Add to head (throws) | O(1) | 1.6 |
| `addLast(E e)` | Add to tail (throws) | O(1) | 1.6 |
| `offerFirst(E e)` | Add to head (returns false) | O(1) | 1.6 |
| `offerLast(E e)` | Add to tail (returns false) | O(1) | 1.6 |
| `removeFirst()` | Remove head (throws) | O(1) | 1.6 |
| `removeLast()` | Remove tail (throws) | O(1) | 1.6 |
| `pollFirst()` | Remove head (returns null) | O(1) | 1.6 |
| `pollLast()` | Remove tail (returns null) | O(1) | 1.6 |
| `getFirst()` | Get head (throws) | O(1) | 1.6 |
| `getLast()` | Get tail (throws) | O(1) | 1.6 |
| `peekFirst()` | Get head (returns null) | O(1) | 1.6 |
| `peekLast()` | Get tail (returns null) | O(1) | 1.6 |

#### Stack Operations (Deque as Stack)
| Method | Description | Equivalent To | Complexity |
|--------|-------------|---------------|------------|
| `push(E e)` | Push onto stack | `addFirst(e)` | O(1) |
| `pop()` | Pop from stack | `removeFirst()` | O(1) |

</details>

---

#### 🔹 ArrayDeque<E>
**Resizable circular array - Preferred Queue/Stack implementation**

<details>
<summary><b>ArrayDeque Characteristics</b></summary>

**Key Points:**
- ✅ **Faster than LinkedList**: Better cache locality
- ✅ **Preferred for Stack/Queue**: Use instead of `Stack` or `LinkedList`
- ❌ **No null elements**: Uses null as sentinel internally
- 📊 **Growth**: Doubles capacity when full (2x)
- 💾 **Memory**: Compact circular array

</details>

---

#### 🌲 PriorityQueue<E>
**Binary min/max heap - priority-ordered**

<details>
<summary><b>📋 PriorityQueue Methods</b></summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `offer(E e)` | Insert with priority | O(log n) | 1.5 |
| `poll()` | Remove min/max element | O(log n) | 1.5 |
| `peek()` | View min/max element | O(1) | 1.5 |

**Key Points:**
- ✅ **Heap-ordered**: Min-heap by default (natural order)
- ⚠️ **Iteration NOT sorted**: Only `poll()` gives sorted order
- ❌ **No null elements**: Cannot compare null
- 🔑 **Custom ordering**: Use Comparator constructor

</details>

---

## Map Interface Tree

### 🗺️ Map<K,V>
**Separate hierarchy - maps unique keys to values**

```
Map Interface
├── HashMap<K,V> (Hash Table with Treeify)
├── LinkedHashMap<K,V> (Insertion/Access Order)
├── TreeMap<K,V> (Red-Black Tree, Sorted)
└── ConcurrentHashMap<K,V> (Thread-Safe)
```

<details>
<summary><b>📋 Map Core Methods (25+ methods)</b></summary>

#### Basic Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `put(K key, V value)` | Adds or replaces entry | O(1) HashMap | 1.2 |
| `get(Object key)` | Gets value by key | O(1) HashMap | 1.2 |
| `remove(Object key)` | Removes entry | O(1) HashMap | 1.2 |
| `containsKey(Object key)` | Checks if key exists | O(1) HashMap | 1.2 |
| `containsValue(Object val)` | Checks if value exists | O(n) | 1.2 |
| `size()` | Returns entry count | O(1) | 1.2 |
| `isEmpty()` | Checks if empty | O(1) | 1.2 |
| `clear()` | Removes all entries | O(n) | 1.2 |

#### View Collections
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `keySet()` | Returns Set of keys | O(1) | 1.2 |
| `values()` | Returns Collection of values | O(1) | 1.2 |
| `entrySet()` | Returns Set of entries | O(1) | 1.2 |

#### Java 8+ Functional Methods
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `getOrDefault(K, V)` | Gets value or default | O(1) | 8 |
| `putIfAbsent(K, V)` | Puts only if key absent | O(1) | 8 |
| `computeIfAbsent(K, Function)` | Computes value if absent | O(1) | 8 |
| `computeIfPresent(K, BiFunction)` | Computes if present | O(1) | 8 |
| `compute(K, BiFunction)` | Computes value unconditionally | O(1) | 8 |
| `merge(K, V, BiFunction)` | Merges values | O(1) | 8 |
| `replace(K, V)` | Replaces if key exists | O(1) | 8 |
| `replace(K, oldV, newV)` | Conditional replace | O(1) | 8 |
| `replaceAll(BiFunction)` | Transforms all values | O(n) | 8 |
| `forEach(BiConsumer)` | Iterates over entries | O(n) | 8 |

#### Factory Methods (Immutable)
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `Map.of(K, V, ...)` | Creates immutable map (up to 10 pairs) | O(n) | 9 |
| `Map.ofEntries(Entry...)` | Creates from entries | O(n) | 9 |
| `Map.entry(K, V)` | Creates single entry | O(1) | 9 |
| `Map.copyOf(Map)` | Immutable copy | O(n) | 10 |

</details>

---

#### 🔹 HashMap<K,V>
**Hash table with treeification - unordered, O(1) operations**

<details>
<summary><b>HashMap Internals & Characteristics</b></summary>

**Key Points:**
- ✅ **Fast operations**: O(1) average for put/get/remove
- ✅ **Treeification**: Linked list → Red-Black tree when bucket > 8 entries (Java 8+)
- ✅ **Allows one null key** and multiple null values
- 📊 **Load factor**: 0.75 (resizes when 75% full)
- 📊 **Capacity**: Always power of 2
- 🔑 **Requires**: Proper `hashCode()` and `equals()` on keys

**Growth Strategy:**
- Initial capacity: 16
- Doubles when size > capacity * loadFactor
- Threshold values: TREEIFY=8, UNTREEIFY=6, MIN_CAPACITY_FOR_TREE=64

</details>

---

#### 🔹 LinkedHashMap<K,V>
**Maintains insertion or access order**

<details>
<summary><b>LinkedHashMap Methods & Characteristics</b></summary>

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `removeEldestEntry(Entry)` | Override for LRU cache | O(1) | 1.4 |

**Constructor Modes:**
- **Insertion-order** (default): `new LinkedHashMap<>()`
- **Access-order** (for LRU cache): `new LinkedHashMap<>(16, 0.75f, true)`

**Key Points:**
- ✅ **Predictable iteration**: Insertion or access order
- ✅ **LRU cache pattern**: Override `removeEldestEntry()`
- 💾 **Slightly more memory**: Doubly-linked list overhead

</details>

---

#### 🌲 TreeMap<K,V> implements NavigableMap<K,V>
**Red-Black tree - sorted by keys, O(log n) operations**

<details>
<summary><b>📋 TreeMap & NavigableMap Methods</b></summary>

#### Basic Sorted Map Operations
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `firstKey()` | Returns smallest key | O(log n) | 1.2 |
| `lastKey()` | Returns largest key | O(log n) | 1.2 |
| `firstEntry()` | Returns entry with smallest key | O(log n) | 6 |
| `lastEntry()` | Returns entry with largest key | O(log n) | 6 |

#### NavigableMap Methods
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `lowerKey(K key)` | Greatest key < key | O(log n) | 6 |
| `floorKey(K key)` | Greatest key ≤ key | O(log n) | 6 |
| `ceilingKey(K key)` | Smallest key ≥ key | O(log n) | 6 |
| `higherKey(K key)` | Smallest key > key | O(log n) | 6 |
| `lowerEntry(K)` / `floorEntry(K)` | Entry queries | O(log n) | 6 |
| `ceilingEntry(K)` / `higherEntry(K)` | Entry queries | O(log n) | 6 |
| `pollFirstEntry()` | Removes & returns first entry | O(log n) | 6 |
| `pollLastEntry()` | Removes & returns last entry | O(log n) | 6 |

#### Range Views
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `subMap(K from, K to)` | Range [from, to) | O(log n) | 1.2 |
| `headMap(K to)` | Keys < to | O(log n) | 1.2 |
| `tailMap(K from)` | Keys ≥ from | O(log n) | 1.2 |
| `descendingMap()` | Reversed view | O(1) | 6 |
| `navigableKeySet()` | NavigableSet of keys | O(1) | 6 |
| `descendingKeySet()` | Reverse key set | O(1) | 6 |

**Key Points:**
- ✅ **Sorted by keys**: Natural order or custom Comparator
- ✅ **Range queries**: Efficient subMap/headMap/tailMap
- ❌ **Slower than HashMap**: O(log n) vs O(1)
- ❌ **No null keys**: Unless using null-safe Comparator
- 🔑 **Uses Comparable/Comparator**: Not hashCode!

</details>

---

#### 🔒 ConcurrentHashMap<K,V>
**Thread-safe with lock-free reads & CAS writes**

<details>
<summary><b>📋 ConcurrentHashMap Methods</b></summary>

#### ConcurrentMap Interface Methods
| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `putIfAbsent(K, V)` | Atomic conditional put | O(1) | 1.5 |
| `remove(K, V)` | Atomic conditional remove | O(1) | 1.5 |
| `replace(K, oldV, newV)` | Atomic conditional replace | O(1) | 1.5 |
| `replace(K, V)` | Atomic replace if exists | O(1) | 1.5 |

**Key Points:**
- ✅ **Thread-safe**: Lock-free reads, CAS-based writes (Java 8+)
- ✅ **High concurrency**: Fine-grained locking per bucket
- ❌ **No null keys or values**: Not allowed
- ⚠️ **Weakly consistent**: Iterators may not reflect recent updates
- 💡 **Prefer over**: `Collections.synchronizedMap()` and `Hashtable`

</details>

---

## Quick Reference by Complexity

### ⚡ O(1) - Constant Time Operations

#### ArrayList
- `get(index)`, `set(index, e)`, `add(e)` (amortized), `size()`, `isEmpty()`

#### LinkedList
- `addFirst(e)`, `addLast(e)`, `removeFirst()`, `removeLast()`, `getFirst()`, `getLast()`

#### HashSet / HashMap
- `add(e)`, `remove(o)`, `contains(o)`, `get(key)`, `put(key, val)`, `containsKey(key)`

#### ArrayDeque
- `offer(e)`, `poll()`, `peek()`, `push(e)`, `pop()`, `addFirst(e)`, `addLast(e)`

---

### 📊 O(n) - Linear Time Operations

#### All Collections
- `contains(o)` (non-hash), `remove(o)` (by object), `clear()`, iteration, `toArray()`

#### ArrayList
- `add(index, e)`, `remove(index)`, `indexOf(o)`, `lastIndexOf(o)`

#### HashMap
- `containsValue(v)`

---

### 🌲 O(log n) - Logarithmic Time (Sorted Structures)

#### TreeSet
- `add(e)`, `remove(o)`, `contains(o)`, `first()`, `last()`, `floor()`, `ceiling()`

#### TreeMap
- `put(k, v)`, `get(k)`, `remove(k)`, `firstKey()`, `lastKey()`, `floorKey()`, `ceilingKey()`

#### PriorityQueue
- `offer(e)`, `poll()`

---

### 🐌 O(n log n) - Linearithmic Time

- `List.sort(Comparator)` - TimSort algorithm
- `Collections.sort(List)` - TimSort algorithm

---

## Method Index

### By Java Version

#### Java 1.2 (Original Collections Framework)
- Core interfaces: `Collection`, `List`, `Set`, `Map`, `Iterator`
- Implementations: `ArrayList`, `LinkedList`, `HashSet`, `TreeSet`, `HashMap`, `TreeMap`

#### Java 1.5 (Generics & Concurrency)
- `Queue`, `PriorityQueue`, `ConcurrentHashMap`, `BlockingQueue`

#### Java 1.6 (NavigableSet/Map)
- `NavigableSet`, `NavigableMap`, `Deque`, `ArrayDeque`
- Methods: `floor()`, `ceiling()`, `lower()`, `higher()`, `pollFirst()`, `pollLast()`

#### Java 8 (Functional Programming)
- Functional methods: `forEach()`, `removeIf()`, `replaceAll()`, `sort()`, `computeIfAbsent()`, `merge()`
- Streams: `stream()`, `parallelStream()`
- Factory helpers: `Map.entry()`

#### Java 9 (Immutable Collections)
- Factory methods: `List.of()`, `Set.of()`, `Map.of()`, `Map.ofEntries()`

#### Java 10 (copyOf)
- `List.copyOf()`, `Set.copyOf()`, `Map.copyOf()`

#### Java 21 (Sequenced Collections)
- `SequencedCollection`, `SequencedSet`, `SequencedMap`
- Methods: `getFirst()`, `getLast()`, `addFirst()`, `addLast()`, `removeFirst()`, `removeLast()`, `reversed()`

---

## 🔗 Related Resources

- [Interactive Collections Hierarchy Mind Map](./collections-mindmap.html) - Visual interactive tree
- [Collection Performance Comparison](./18-collection-performance.md) - Detailed benchmarks
- [Thread-Safe Collections](./19-thread-safe-collections.md) - Concurrent collections guide

---

[← Back to Collections Framework](./README.md) | [Home](../../README.md)
