## 2024-05-24 - API Optimization in `examples/python/get_campaigns.py`
**Learning:** `requests.get` without an explicit `session` will create a new TCP connection for each call, significantly increasing network overhead and latency in applications that repeatedly hit the same domain (like pagination loops).
**Action:** When making API requests inside a loop or function, accept an optional `session` object to enable connection pooling (`session.get` instead of `requests.get`). Also, always specify a `timeout` to prevent indefinite hanging, and a high `limit` to minimize pagination overhead.
