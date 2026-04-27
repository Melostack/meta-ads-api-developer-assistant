import os
import requests
import json
import time

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 50
    }
    
    try:
        # Optimization: use connection pooling if a session is passed, otherwise fallback to requests
        # Added timeout=10 to prevent indefinite hanging
        req_func = session.get if session else requests.get
        response = req_func(url, params=params, timeout=10)
        
        if response.status_code != 200:
            print(f"Error: {response.status_code}")
            print(response.text)
            return None

        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        if getattr(e, 'response', None) is not None:
            print(e.response.text)
        return None

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # Optimization: Use a session for multiple repeated calls to the API
    # to significantly reduce TCP handshake latency via connection pooling.
    print("Fetching campaigns with connection pooling...")
    start_time = time.time()
    with requests.Session() as session:
        # Simulating multiple pagination fetches or repeated calls
        for _ in range(3):
            data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
    end_time = time.time()

    if data:
        print(f"Sample data retrieved in {end_time - start_time:.2f} seconds.")
        print(json.dumps(data.get('data', [])[:1], indent=2))
