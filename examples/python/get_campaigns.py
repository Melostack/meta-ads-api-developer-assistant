import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.

    Args:
        ad_account_id (str): The ID of the ad account (e.g., 'act_12345').
        access_token (str): The access token for the API.
        session (requests.Session, optional): A session object for connection pooling.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    # Use provided session or default to requests
    # Using a session allows for connection pooling (keep-alive) across multiple requests
    req = session if session else requests

    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        # Increased limit to 100 to reduce the number of API calls for large accounts.
        # Fewer round-trips = faster execution.
        'limit': 100
    }
    
    response = req.get(url, params=params)
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        print(response.text)
        return None
        
    return response.json()

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # Use a session for better performance (connection reuse)
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(json.dumps(data, indent=2))
