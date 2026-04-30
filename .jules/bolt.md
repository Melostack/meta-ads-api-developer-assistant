## 2024-05-24 - Single API Call Connection Pooling Overhead
**Learning:** Connection pooling (`requests.Session()`) on single, non-paginated API requests introduces unnecessary overhead.
**Action:** These optimizations should only be applied to scripts that actually perform multiple or paginated API calls.
