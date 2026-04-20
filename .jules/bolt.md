## 2024-04-20 - Edge Case in Paginated Error Handling
**Learning:** When fetching paginated API results with connection pooling, breaking on a subsequent error mid-pagination can result in dropping all accumulated data if an early return drops the list. Properly handled loops should break and then return the correctly wrapped accumulated data.
**Action:** When implementing pagination, always ensure partial successes are correctly wrapped in the expected return structure (e.g., `{'data': all_results}`) when breaking out of loops due to exceptions or non-200 status codes.
