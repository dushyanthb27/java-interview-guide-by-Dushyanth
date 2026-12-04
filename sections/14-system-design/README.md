# System Design Questions (Bonus)

[Home](../../README.md) > System Design Questions

---

## Overview
System design questions in Java interviews test your ability to apply Java concepts to real-world architectural problems. Each question involves designing a component using Java's core libraries and patterns.

## Prerequisites
- [Multithreading & Concurrency](../04-multithreading-concurrency/README.md)
- [Collections Framework](../03-collections-framework/README.md)
- [Performance Optimization](../12-performance-optimization/README.md)

## Question Index
| # | Question | Difficulty | File |
|---|----------|------------|---\n
### ⚠️ Gotchas

- **Memory Leaks & Object Reference Retention**: Unintentional object retention via static references, unclosed resource handles, or long-lived caches preventing Garbage Collection.
- **Concurrency & Thread Safety**: Assuming thread safety on standard collections (`ArrayList`, `HashMap`) or primitives, leading to race conditions and data corruption.
- **Exception Masking & Swallowing**: Catching generic `Exception` or `Throwable` without proper logging, rethrowing, or handling suppressed exceptions in try-with-resources.
- **Performance Antipatterns**: Excessive object allocation in tight loops, improper stream boxing/unboxing overhead, or inefficient synchronization blocks causing thread contention.
\n---\n|
| 1 | Design a Thread Pool | 🟠 | [01-design-thread-pool.md](./01-design-thread-pool.md) |
| 2 | Design a Cache (LRU) | 🟠 | [02-design-cache.md](./02-design-cache.md) |
| 3 | Design a Connection Pool | 🟠 | [03-design-connection-pool.md](./03-design-connection-pool.md) |
| 4 | Design a Message Queue | 🔴 | [04-design-message-queue.md](./04-design-message-queue.md) |
| 5 | Design a Rate Limiter | 🟠 | [05-design-rate-limiter.md](./05-design-rate-limiter.md) |
| 6 | Design a Simple File System | 🟠 | [06-design-file-system.md](./06-design-file-system.md) |
| 7 | Design a URL Shortener | 🟡 | [07-design-url-shortener.md](./07-design-url-shortener.md) |
| 8 | Design a Distributed Counter | 🔴 | [08-design-distributed-counter.md](./08-design-distributed-counter.md) |
| 9 | Design a Leaderboard | 🟠 | [09-design-leaderboard.md](./09-design-leaderboard.md) |
| 10 | Design a Chat System | 🔴 | [10-design-chat-system.md](./10-design-chat-system.md) |

## Key Takeaways
- System design questions test your ability to apply concurrency, collections, and patterns
- Start with requirements/API, then data structures, then concurrency, then optimization
- Thread safety is a key consideration in all designs
- Consider scalability, fault tolerance, and monitoring from the start

## Related Sections
- [Multithreading & Concurrency](../04-multithreading-concurrency/README.md)
- [Collections Framework](../03-collections-framework/README.md)
- [Performance Optimization](../12-performance-optimization/README.md)
- [Competitive Programming & Algorithm Patterns](../16-competitive-programming/README.md) - Graph algorithms, Union-Find, and Trie for system design problems
