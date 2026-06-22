## 2024-10-25 - Filter Zero-Spend Meta Campaigns
**Learning:** For Meta Graph API Insights queries, fetching performance data without filtering returns a massive amount of empty data for inactive/paused campaigns, vastly inflating payload sizes and slowing down processing (like in n8n nodes).
**Action:** Always append `&filtering=[{"field":"spend","operator":"GREATER_THAN","value":0}]` when requesting campaign insights to skip processing cold/empty campaign data at the API level.
