# Measure performance when relevant
Capture a comparable baseline for the actual slow journey. Identify the bottleneck with available traces, query plans, or request timings before adding caches, indexes, memoization, or new workers. Change one justified cause and measure again with the same scenario.

Separate laboratory measurements from real-user field data. Do not claim field Core Web Vitals from a screenshot, a single trace, or Lighthouse alone. For database plans, understand scan/cardinality/index behavior; EXPLAIN ANALYZE executes the query, so evaluate its side effects and target before using it. Prefer the simplest change that improves the measured user experience.
