## 2025-03-02 - Connection pooling and pagination limit in Python
**Learning:** For Meta Graph API interaction using Python `requests`, creating new connections for each paginated request or loop iteration has high TCP/TLS handshake overhead. Additionally, the default limit of 50 causes unnecessary pagination overhead for large datasets.
**Action:** Always accept an optional `session` argument to enable connection pooling via `requests.Session()`. Increase the `limit` parameter (e.g., to 100) when fetching data to reduce the number of required API calls.
