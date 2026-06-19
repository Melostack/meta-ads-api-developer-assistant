## 2024-10-24 - Single Request Optimizations
**Learning:** Applying connection pooling, JSON pre-calculation, and high payload limits to single, non-paginated API calls introduces overhead and yields no measurable impact in this codebase.
**Action:** Avoid retrofitting pagination or applying repeated-call optimizations to cold paths like single-page API fetchers.
