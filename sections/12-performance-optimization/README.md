# Java Performance Optimization

[Home](../../README.md) > Java Performance Optimization

---

## Overview
Performance optimization requires understanding JVM internals, data structures, algorithms, and profiling techniques. This section covers practical optimization strategies from JVM tuning to code-level improvements.

## Prerequisites
- [JVM Internals](../07-jvm-internals/README.md)
- [Memory Management](../10-memory-management/README.md)
- [Collections Framework](../03-collections-framework/README.md)
- [Multithreading & Concurrency](../04-multithreading-concurrency/README.md)

## Question Index
| # | Question | Difficulty | File |
|---|----------|------------|---\n
### ⚠️ Gotchas

- **Memory Leaks & Object Reference Retention**: Unintentional object retention via static references, unclosed resource handles, or long-lived caches preventing Garbage Collection.
- **Concurrency & Thread Safety**: Assuming thread safety on standard collections (`ArrayList`, `HashMap`) or primitives, leading to race conditions and data corruption.
- **Exception Masking & Swallowing**: Catching generic `Exception` or `Throwable` without proper logging, rethrowing, or handling suppressed exceptions in try-with-resources.
- **Performance Antipatterns**: Excessive object allocation in tight loops, improper stream boxing/unboxing overhead, or inefficient synchronization blocks causing thread contention.
\n---\n|
| 1 | How to tune the JVM for performance? | 🟠 | [q01](./q01-jvm-tuning.md) |
| 2 | How to optimize garbage collection? | 🟠 | [q02](./q02-gc-optimization.md) |
| 3 | Memory management optimization techniques | 🟠 | [q03](./q03-memory-management-perf.md) |
| 4 | How to optimize concurrent code? | 🟠 | [q04](./q04-concurrency-optimization.md) |
| 5 | Collection performance optimization | 🟡 | [q05](./q05-collection-performance.md) |
| 6 | String handling optimization | 🟡 | [q06](./q06-string-optimization.md) |
| 7 | I/O performance optimization | 🟠 | [q07](./q07-io-optimization.md) |
| 8 | JDBC and database optimization | 🟠 | [q08](./q08-jdbc-optimization.md) |
| 9 | Caching strategies in Java | 🟠 | [q09](./q09-caching-strategies.md) |
| 10 | Profiling tools and techniques | 🟠 | [q10](./q10-profiling-tools.md) |
| 11 | Benchmarking with JMH | 🟠 | [q11](./q11-benchmarking-jmh.md) |
| 12 | Are micro-optimizations worth it? | 🟡 | [q12](./q12-micro-optimizations.md) |
| 13 | Algorithm selection for performance | 🟡 | [q13](./q13-algorithm-selection.md) |
| 14 | Data structure selection guide | 🟡 | [q14](./q14-data-structure-selection.md) |
| 15 | Application startup optimization | 🟠 | [q15](./q15-startup-optimization.md) |

## Key Takeaways
- Always measure before optimizing (profile first, optimize second)
- JVM tuning should focus on GC pause times and heap sizing
- StringBuilder for string concatenation in loops
- Right data structure choice often matters more than code-level optimization
- JMH is the gold standard for Java micro-benchmarking

## Related Sections
- [JVM Internals](../07-jvm-internals/README.md)
- [Memory Management](../10-memory-management/README.md)
- [Multithreading & Concurrency](../04-multithreading-concurrency/README.md)
- [Competitive Programming & Algorithm Patterns](../16-competitive-programming/README.md) - Algorithm complexity and optimization patterns
