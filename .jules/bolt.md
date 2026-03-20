## 2024-05-24 - TCP Handshake Overhead in Graph API
**Learning:** Making repeated direct `requests.get()` calls to the Meta Graph API incurs significant TCP handshake overhead, especially when paginating through large datasets or making multiple distinct endpoint calls sequentially.
**Action:** Implement connection pooling by explicitly passing an optional `requests.Session()` object to Python functions interacting with the Graph API. Use `session.get(...) if session else requests.get(...)` to reuse connections when available, while preserving backward compatibility.
