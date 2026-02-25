import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.

    Args:
        ad_account_id (str): The Ad Account ID (e.g., 'act_123').
        access_token (str): Meta Graph API Access Token.
        session (requests.Session, optional): A session object for connection pooling.
            If provided, it will be used for the request.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    # Optimization: Increased limit to 100 to reduce pagination overhead
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100
    }
    
    # Optimization: Use passed session for connection pooling if available
    req = session or requests

    # Optimization: Added timeout to prevent hanging
    try:
        response = req.get(url, params=params, timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return None
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        print(response.text)
        return None
        
    return response.json()

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN)
    if data:
        print(json.dumps(data, indent=2))
