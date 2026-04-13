## 2024-05-20 - Pagination Parameter Duplication
**Learning:** The Meta Graph API's 'next' pagination URL already encodes the original query parameters. Passing the `params` dictionary to `requests.get` alongside the 'next' URL will duplicate parameters and potentially cause API errors.
**Action:** Always set `params = None` before fetching the 'next' URL during pagination loops to ensure cleanly formed requests.
