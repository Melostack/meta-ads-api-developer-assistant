## 2026-04-22 - Network Requests Overhead
**Learning:** Python script was invoking a new TCP handshake for every paginated API request, leading to significant overhead on large accounts.
**Action:** When implementing pagination, use `requests.Session()` to pool connections and keep TCP connections alive.
