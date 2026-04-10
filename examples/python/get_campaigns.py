import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    ⚡ Bolt Optimization: Added connection pooling support and higher limits, preserving original pagination behavior.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100 # ⚡ Increased limit to reduce total pagination requests for callers
    }
    
    try:
        # ⚡ Use connection pooling if session provided to reduce TCP/TLS overhead on multiple calls
        req_func = session.get if session else requests.get
        response = req_func(url, params=params, timeout=10) # ⚡ Added timeout
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching campaigns: {e}")
        if getattr(e, 'response', None) is not None:
            print(e.response.text)
        return None

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN)
    if data:
        print(json.dumps(data, indent=2))
