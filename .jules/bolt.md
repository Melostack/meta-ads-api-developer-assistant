## 2024-04-09 - Connection Pooling in requests
**Learning:** Applying connection pooling (`requests.Session()`) and high payload limits (e.g., `limit=100`) to single, non-paginated API requests introduces unnecessary overhead. These optimizations should only be applied to scripts that actually perform multiple or paginated API calls.
**Action:** When implementing connection pooling, ensure the script contains multiple requests or pagination. Also, always add a `.gitignore` to prevent committing `__pycache__` artifacts.
