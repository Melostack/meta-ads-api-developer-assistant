## 2025-02-25 - Python Example Anti-Patterns
**Learning:** Python examples in `examples/python/` often demonstrate simple usage (e.g., `requests.get`) without performance best practices (connection pooling, timeouts, high limits). Since users copy these examples, this propagates inefficiency.
**Action:** Always refactor example code to include optional `session` handling and explicit timeouts/limits, making the "copy-paste" code production-ready by default.
