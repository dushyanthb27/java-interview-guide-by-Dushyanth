### New Collection Methods (Java 9+)

```java
// Create a Set from a Map's entries (keys only)
Set<E> setFromMap = Collections.newSetFromMap(Map<K, V> map);

// Create a LIFO queue from a Collection (removes from head)
Queue<E> queue = Collections.asLifoQueue(Collection<? extends E> c);

// Find first index of a sublist
int index = Collections.indexOfSubList(List<? extends E> list, List<? extends E> subList);

// Find last index of a sublist
int lastIndex = Collections.lastIndexOfSubList(List<? extends E> list, List<? extends E> subList);
```

**Key Details:**
- `newSetFromMap`: Creates a HashSet containing the keys from the map
- `asLifoQueue`: Returns a queue that removes elements from the head (LIFO behavior)
- `indexOfSubList`: Returns the first position where the sublist appears in the list
- `lastIndexOfSubList`: Returns the last position where the sublist appears in the list

**Example Usage:**
```java
// newSetFromMap
Map<String, Integer> config = Map.of("timeout", 30, "retries", 3);
Set<String> keys = Collections.newSetFromMap(config);  // {"timeout", "retries"}

// asLifoQueue
List<String> items = List.of("A", "B", "C");
Queue<String> stack = Collections.asLifoQueue(items);  // Removes "C" first
stack.poll();  // "C"
stack.poll();  // "B"
stack.poll();  // "A"

// indexOfSubList
List<String> full = List.of("A", "B", "C", "D", "E");
List<String> sub = List.of("C", "D");
int pos = Collections.indexOfSubList(full, sub);  // 2

// lastIndexOfSubList
List<String> full2 = List.of("A", "B", "C", "D", "E", "C", "D");
int lastPos = Collections.lastIndexOfSubList(full2, sub);  // 5
```