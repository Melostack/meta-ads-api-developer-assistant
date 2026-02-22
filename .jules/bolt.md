## 2024-05-22 - Correct Usage of requests.Session for Pooling
**Learning:** Using `with requests.Session() as session:` inside a function that makes a single request does NOT enable connection pooling across multiple function calls. It only pools connections within that block.
**Action:** Always accept an optional `session` argument in API wrapper functions to allow the caller to manage the session lifecycle and achieve true connection pooling.
