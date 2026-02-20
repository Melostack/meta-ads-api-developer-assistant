## 2024-05-22 - [Optimizing Graph API Interaction in Examples]
**Learning:** The example scripts use `requests.get` directly without sessions or timeouts, and use default pagination limits. This leads to inefficient connection usage and potential hangs.
**Action:** Always wrap Graph API calls in `requests.Session()` for connection pooling and explicitly set `limit=100` (or max allowed) to minimize round trips. Enforce timeouts.
