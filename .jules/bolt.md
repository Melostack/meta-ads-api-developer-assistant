## 2024-06-26 - Semantic Changes as Optimizations
**Learning:** Adding business logic filters (like `spend > 0`) to Insights API queries is a functional change that alters semantic meaning and drops data, rather than just a performance optimization.
**Action:** Never apply optimizations that change the actual data returned by the application unless explicitly requested. Always preserve existing functionality exactly.
