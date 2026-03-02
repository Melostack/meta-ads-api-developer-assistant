import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    Optionally accepts a requests.Session() to enable connection pooling
    and reduce TCP handshake overhead.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100  # Increased limit to 100 to reduce pagination overhead
    }
    
    req_func = session.get if session else requests.get
    
    try:
        # Added timeout=10 to prevent indefinite hanging
        response = req_func(url, params=params, timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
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
    
    # Using a session for connection pooling optimization
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(json.dumps(data, indent=2))
