# Meta Ads API Developer Assistant (Gemini CLI Extension)

**TL;DR:** This extension for the Gemini CLI helps you develop with the Meta Ads Graph API and create n8n automations. Use natural language to query insights, generate Python scripts, and build n8n workflows.

## Overview

The Meta Ads API Developer Assistant streamlines workflows for developers and automation engineers working with Meta's advertising platform. It combines the power of the Meta Graph API with n8n automation patterns.

*   **Query Insights:** Build complex reporting queries for the `/insights` edge.
*   **Generate Python Code:** Create scripts using the Meta Business SDK.
*   **n8n Automation:** Generate ready-to-paste n8n nodes and workflows for Meta Ads.
*   **Graph API Context:** Deep understanding of Nodes (Account, Campaign, AdSet, Ad) and Edges.

## Key Features

*   **Insight Query Builder:** Ask for specific metrics and breakdowns.
    *   *"Show me CPM and CTR by region for the last 7 days."*
    *   *"Break down spend by platform and device for my active campaigns."*

*   **Python Code Generation:** Get executable scripts for management tasks.
    *   *"Create a Python script to update the daily budget of all campaigns in 'act_12345'."*
    *   *"Generate code to fetch all ads with 'PROMO' in their name."*

*   **n8n Workflow Generator:** Specialized in creating automation logic.
    *   *"Generate an n8n HTTP Request node to pause an Ad Set."*
    *   *"Create a workflow that sends a Slack alert when a campaign's CPC exceeds $2.00."*

## Supported Integrations

*   **Python (Meta Business SDK)**
*   **n8n (HTTP Request & Meta Ads Nodes)**
*   **Direct Graph API (cURL)**

## Meta Ads vs. Google Ads

Unlike GAQL (SQL-like), Meta Ads uses a **Graph structure**:
- **Nodes:** Objects with unique IDs (`act_<ID>`, `campaign_id`).
- **Edges:** Connections between nodes (e.g., `campaign/ads`, `account/insights`).
- **Nested Requests:** Use field expansion like `fields=name,insights{spend,reach}`.

## Setup

1.  **Clone the Extension:** 
    ```bash
    git clone https://github.com/your-username/meta-ads-api-developer-assistant
    ```
2.  **Install Gemini CLI:** Ensure you have the [Gemini CLI](https://github.com/google-gemini/gemini-cli) installed.
3.  **Configure Credentials:**
    - Get a Meta **Access Token** (System User token recommended).
    - Ensure your `act_AD_ACCOUNT_ID` is ready.

## Directory Structure

*   `examples/`: Reference scripts and n8n JSON templates.
*   `skills/`: Specialized AI instructions for Insights and n8n.
*   `GEMINI.md`: Core knowledge base for the Meta Graph API.
*   `saved_code/`: Where your generated scripts will be saved.

## Mutate Operations

The Assistant can generate code for mutations (Create/Update/Delete) but will **not** execute them directly for safety. You should review and execute these scripts manually or within your n8n environment.

## License

Apache License 2.0.
