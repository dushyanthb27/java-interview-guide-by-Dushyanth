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

<h2 style="font-size: 26px; font-weight: bold; margin-top: 20px; border-bottom: 2px solid #0366d6; padding-bottom: 6px;">🌳 1. Iterable&lt;T&gt;</h2>

<div style="margin-left: 20px; border-left: 3px solid #0366d6; padding-left: 16px; margin-top: 12px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 18px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(3, 102, 214, 0.08); border-radius: 4px; padding-left: 8px;">📂 Root Interface (Enables for-each loops)</summary>

<div style="margin-top: 12px; padding-left: 8px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(88, 166, 255, 0.08); border-radius: 4px; padding-left: 8px;">📋 Iterable Methods</summary>

<div style="margin-top: 8px;">

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `iterator()` | Returns iterator over elements | O(1) | 1.2 |
| `forEach(Consumer action)` | Performs action for each element | O(n) | 8 |
| `spliterator()` | Creates Spliterator for parallel processing | O(1) | 8 |

</div>
</details>

</div>
</details>

<h3 style="font-size: 22px; font-weight: bold; margin-top: 24px; border-bottom: 2px solid #28a745; padding-bottom: 6px;">📦 1.1 Collection&lt;E&gt; extends Iterable&lt;T&gt;</h3>

<div style="margin-left: 20px; border-left: 3px solid #28a745; padding-left: 16px; margin-top: 12px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 18px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(40, 167, 69, 0.08); border-radius: 4px; padding-left: 8px;">📂 Base Interface for Single-Element Collections</summary>

<div style="margin-top: 12px; padding-left: 8px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(133, 232, 157, 0.08); border-radius: 4px; padding-left: 8px;">📋 Collection Methods</summary>

<div style="margin-top: 8px;">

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

</div>
</details>

<h4 style="font-size: 20px; font-weight: bold; margin-top: 24px; border-bottom: 1px solid #f9826c; padding-bottom: 4px;">Sub-interfaces of Collection&lt;E&gt;</h4>

<h4 style="font-size: 18px; font-weight: bold; margin-top: 16px;">🎯 1.1.1 List&lt;E&gt; extends Collection&lt;E&gt;</h4>

<div style="margin-left: 20px; border-left: 3px solid #f9826c; padding-left: 16px; margin-top: 12px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(249, 130, 108, 0.08); border-radius: 4px; padding-left: 8px;">📂 Ordered Sequence with Positional Access</summary>

<div style="margin-top: 12px; padding-left: 8px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(255, 162, 156, 0.08); border-radius: 4px; padding-left: 8px;">📋 List Methods</summary>

<div style="margin-top: 8px;">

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

</div>
</details>

<h5 style="font-size: 16px; font-weight: bold; margin-top: 16px;">List Implementations</h5>

<div style="margin-left: 20px; border-left: 3px solid #db6d28; padding-left: 16px; margin-top: 10px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(219, 109, 40, 0.08); border-radius: 4px; padding-left: 8px;">📂 Concrete Classes (ArrayList, LinkedList, Vector, Stack)</summary>

<div style="margin-top: 12px; padding-left: 8px;">

- **🔹 ArrayList&lt;E&gt;** *(Resizable array implementation - O(1) random access)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(227, 98, 9, 0.08); border-radius: 4px; padding-left: 8px;">ArrayList-Specific Methods & Info</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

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

  </div>
  </details>

- **🔹 LinkedList&lt;E&gt;** *(Doubly-linked list - O(1) operations at both ends)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(227, 98, 9, 0.08); border-radius: 4px; padding-left: 8px;">LinkedList-Specific Methods & Info</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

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

  </div>
  </details>

- **🔹 Vector&lt;E&gt;** *(Legacy Synchronized Resizable Array)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(227, 98, 9, 0.08); border-radius: 4px; padding-left: 8px;">Vector-Specific Methods & Info</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Method | Description | Complexity | Since |
  |--------|-------------|------------|-------|
  | `addElement(E e)` | Legacy add method | O(1) | 1.0 |

  </div>
  </details>

- **🔹 Stack&lt;E&gt;** *(Legacy LIFO Stack extending Vector)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(227, 98, 9, 0.08); border-radius: 4px; padding-left: 8px;">Stack-Specific Methods & Info</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Method | Description | Complexity | Since |
  |--------|-------------|------------|-------|
  | `push(E item)` | Pushes onto stack | O(1) | 1.0 |
  | `pop()` | Pops from stack | O(1) | 1.0 |
  | `peek()` | Inspects top | O(1) | 1.0 |

  </div>
  </details>

</div>
</details>

</div>
</details>

</div>
</details>

<h4 style="font-size: 18px; font-weight: bold; margin-top: 20px;">🎯 1.1.2 Set&lt;E&gt; extends Collection&lt;E&gt;</h4>

<div style="margin-left: 20px; border-left: 3px solid #6f42c1; padding-left: 16px; margin-top: 12px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(111, 66, 193, 0.08); border-radius: 4px; padding-left: 8px;">Collection with Unique Elements (No Duplicates)</summary>

<div style="margin-top: 12px; padding-left: 8px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(163, 113, 247, 0.08); border-radius: 4px; padding-left: 8px;">Set Methods</summary>

<div style="margin-top: 8px;">

| Method | Description | Complexity | Since |
|--------|-------------|------------|-------|
| `Set.of(E...)` | Creates immutable set | O(n) | 9 |
| `Set.copyOf(Collection)` | Immutable copy | O(n) | 10 |

**Contract**: No duplicate elements allowed (based on `equals()`)

</div>
</details>

<h5 style="font-size: 16px; font-weight: bold; margin-top: 16px;">Set Implementations</h5>

<div style="margin-left: 20px; border-left: 3px solid #5a32a3; padding-left: 16px; margin-top: 10px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(90, 50, 163, 0.08); border-radius: 4px; padding-left: 8px;">Concrete Classes (HashSet, LinkedHashSet, TreeSet)</summary>

<div style="margin-top: 12px; padding-left: 8px;">

- **🔹 HashSet&lt;E&gt;** *(Backed by HashMap - unordered, O(1) operations)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(138, 99, 210, 0.08); border-radius: 4px; padding-left: 8px;">HashSet Characteristics</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Operation | Complexity | Notes |
  |-----------|------------|-------|
  | `add(E e)` | O(1) avg | O(n) worst case (all collisions) |
  | `remove(Object o)` | O(1) avg | |
  | `contains(Object o)` | O(1) avg | |
  | Iteration | O(capacity + n) | Iterates over entire hash table |

  </div>
  </details>

- **🔹 LinkedHashSet&lt;E&gt;** *(Maintains insertion order via doubly-linked list)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(138, 99, 210, 0.08); border-radius: 4px; padding-left: 8px;">LinkedHashSet Characteristics</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Operation | Complexity | Notes |
  |-----------|------------|-------|
  | `add(E e)` | O(1) | |
  | `remove(Object o)` | O(1) | |
  | `contains(Object o)` | O(1) | |
  | Iteration | O(n) | Predictable insertion order |

  </div>
  </details>

- **🌲 TreeSet&lt;E&gt; implements NavigableSet&lt;E&gt;** *(Red-Black tree - sorted order)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(138, 99, 210, 0.08); border-radius: 4px; padding-left: 8px;">TreeSet & NavigableSet Methods</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Method | Description | Complexity | Since |
  |--------|-------------|------------|-------|
  | `first()` / `last()` | Returns smallest/largest element | O(log n) | 1.2 |
  | `lower(E)` / `higher(E)` | Greatest < e / Smallest > e | O(log n) | 6 |
  | `floor(E)` / `ceiling(E)` | Greatest <= e / Smallest >= e | O(log n) | 6 |
  | `subSet(E, E)` | Range view | O(log n) | 1.2 |

  </div>
  </details>

</div>
</details>

</div>
</details>

</div>
</details>

<h4 style="font-size: 18px; font-weight: bold; margin-top: 20px;">🔄 1.1.3 Queue&lt;E&gt; & Deque&lt;E&gt; extends Collection&lt;E&gt;</h4>

<div style="margin-left: 20px; border-left: 3px solid #005cc5; padding-left: 16px; margin-top: 12px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(0, 92, 197, 0.08); border-radius: 4px; padding-left: 8px;">FIFO Collection & Double-Ended Queue</summary>

<div style="margin-top: 12px; padding-left: 8px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(33, 136, 255, 0.08); border-radius: 4px; padding-left: 8px;">Queue & Deque Methods</summary>

<div style="margin-top: 8px;">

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

</div>
</details>

<h5 style="font-size: 16px; font-weight: bold; margin-top: 16px;">Queue Implementations</h5>

<div style="margin-left: 20px; border-left: 3px solid #032f62; padding-left: 16px; margin-top: 10px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(3, 47, 98, 0.08); border-radius: 4px; padding-left: 8px;">Concrete Classes (ArrayDeque, PriorityQueue, BlockingQueue)</summary>

<div style="margin-top: 12px; padding-left: 8px;">

- **🔹 ArrayDeque&lt;E&gt;** *(Resizable circular array - Preferred Queue/Stack)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(31, 111, 235, 0.08); border-radius: 4px; padding-left: 8px;">ArrayDeque Characteristics</summary>

  <div style="margin-top: 8px; padding-left: 8px;">
  - ✅ Faster than LinkedList (better cache locality)
  - ✅ Preferred for Stack/Queue
  - ❌ No null elements allowed
  </div>
  </details>

- **🌲 PriorityQueue&lt;E&gt;** *(Binary min/max heap - priority-ordered)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(31, 111, 235, 0.08); border-radius: 4px; padding-left: 8px;">PriorityQueue Methods</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Method | Description | Complexity | Since |
  |--------|-------------|------------|-------|
  | `offer(E e)` | Insert with priority | O(log n) | 1.5 |
  | `poll()` | Remove min/max element | O(log n) | 1.5 |
  | `peek()` | View min/max element | O(1) | 1.5 |

  </div>
  </details>

- **🔒 BlockingQueue&lt;E&gt;** *(Thread-safe queue with blocking put/take)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(31, 111, 235, 0.08); border-radius: 4px; padding-left: 8px;">BlockingQueue Methods & Implementations</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Method | Description | Complexity | Since |
  |--------|-------------|------------|-------|
  | `put(E e)` | Blocks if full | O(1) | 1.5 |
  | `take()` | Blocks if empty | O(1) | 1.5 |

  **Implementations:** `ArrayBlockingQueue`, `LinkedBlockingQueue`, `SynchronousQueue`

  </div>
  </details>

</div>
</details>

</div>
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

<h2 style="font-size: 26px; font-weight: bold; margin-top: 20px; border-bottom: 2px solid #e36209; padding-bottom: 6px;">🗺️ 2. Map&lt;K,V&gt;</h2>

<div style="margin-left: 20px; border-left: 3px solid #e36209; padding-left: 16px; margin-top: 12px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 18px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(227, 98, 9, 0.08); border-radius: 4px; padding-left: 8px;">Separate Hierarchy (Key-Value Pairs)</summary>

<div style="margin-top: 12px; padding-left: 8px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 16px; font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(246, 106, 10, 0.08); border-radius: 4px; padding-left: 8px;">Map Methods</summary>

<div style="margin-top: 8px;">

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

</div>
</details>

<h5 style="font-size: 16px; font-weight: bold; margin-top: 16px;">Map Implementations</h5>

<div style="margin-left: 20px; border-left: 3px solid #b08800; padding-left: 16px; margin-top: 10px;">

<details style="margin-top: 10px; font-size: 16px;">
<summary style="font-size: 17px; font-weight: bold; cursor: pointer; padding: 6px 0; background: rgba(176, 136, 0, 0.08); border-radius: 4px; padding-left: 8px;">Concrete Classes (HashMap, LinkedHashMap, TreeMap, ConcurrentHashMap)</summary>

<div style="margin-top: 12px; padding-left: 8px;">

- **🔹 HashMap&lt;K,V&gt;** *(Hash table with treeification - unordered, O(1))*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(255, 211, 61, 0.08); border-radius: 4px; padding-left: 8px;">HashMap Internals & Characteristics</summary>

  <div style="margin-top: 8px; padding-left: 8px;">
  - Treeifies to Red-Black tree when bucket > 8 entries (Java 8+)
  - Allows one null key and multiple null values
  - Load factor: 0.75 (resizes when 75% full)
  </div>
  </details>

- **🔹 LinkedHashMap&lt;K,V&gt;** *(Maintains insertion or access order)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(255, 211, 61, 0.08); border-radius: 4px; padding-left: 8px;">LinkedHashMap & LRU Cache</summary>

  <div style="margin-top: 8px; padding-left: 8px;">
  - Supports access-order mode for LRU cache (`removeEldestEntry()`)
  </div>
  </details>

- **🌲 TreeMap&lt;K,V&gt; implements NavigableMap&lt;K,V&gt;** *(Red-Black tree, sorted by keys)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(255, 211, 61, 0.08); border-radius: 4px; padding-left: 8px;">TreeMap Methods</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Method | Description | Complexity | Since |
  |--------|-------------|------------|-------|
  | `firstKey()` / `lastKey()` | Smallest/largest key | O(log n) | 1.2 |
  | `floorKey()` / `ceilingKey()` | Nearest key queries | O(log n) | 6 |
  | `subMap(K, K)` | Range view | O(log n) | 1.2 |

  </div>
  </details>

- **🔒 ConcurrentHashMap&lt;K,V&gt;** *(Thread-safe with lock-free reads & CAS writes)*
  <details style="margin-top: 8px; font-size: 15px;">
  <summary style="font-weight: bold; cursor: pointer; padding: 4px 0; background: rgba(255, 211, 61, 0.08); border-radius: 4px; padding-left: 8px;">ConcurrentHashMap Methods</summary>

  <div style="margin-top: 8px; padding-left: 8px;">

  | Method | Description | Complexity | Since |
  |--------|-------------|------------|-------|
  | `putIfAbsent(K, V)` | Atomic conditional put | O(1) | 1.5 |
  | `replace(K, oldV, newV)` | Atomic conditional replace | O(1) | 1.5 |

  </div>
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