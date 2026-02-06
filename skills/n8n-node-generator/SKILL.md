# Skill: Meta n8n Generator

This skill generates ready-to-use n8n node configurations (JSON) for interacting with the Meta Ads API.

## Principles

- **Node Choice:** Default to the `n8n-nodes-base.httpRequest` node for advanced Graph API calls.
- **Authentication:** Use a placeholder `{{ $credentials.metaAdsToken }}` or instructions to set up a Header.
- **Formatting:** Provide the JSON in a code block labeled `json (n8n node)`.

## Template Structure

```json
{
  "parameters": {
    "url": "https://graph.facebook.com/v19.0/act_{{AD_ACCOUNT_ID}}/insights",
    "method": "GET",
    "authentication": "genericCredentialType",
    "genericAuthType": "httpHeaderAuth",
    "queryParameters": {
      "parameters": [
        { "name": "access_token", "value": "={{$credentials.token}}" },
        { "name": "date_preset", "value": "yesterday" },
        { "name": "level", "value": "campaign" },
        { "name": "fields", "value": "campaign_name,spend,impressions,actions" }
      ]
    }
  },
  "name": "Meta Ads Insights",
  "type": "n8n-nodes-base.httpRequest",
  "typeVersion": 4.1
}
```

## Guidance
- Instruct the user to change the `AD_ACCOUNT_ID`.
- Remind them that Meta returns `actions` as an array, and they might need a **Split In Batches** or **Item Lists** node afterwards.
