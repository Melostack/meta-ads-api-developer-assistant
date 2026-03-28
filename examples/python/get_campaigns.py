import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    Optionally accepts a requests.Session() to enable connection pooling.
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
        # Optimization: Use connection pooling if session is provided to reduce TCP handshake overhead.
        # Add a timeout of 10s to prevent indefinite hanging on network issues.
        req_func = session.get if session else requests.get
        response = req_func(url, params=params, timeout=10)
        
        if response.status_code != 200:
            print(f"Error: {response.status_code}")
            print(response.text)
            return None

        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Network error occurred: {e}")
        return None

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # Optimization: Use a session context manager for connection pooling across multiple calls.
    # We demonstrate this by fetching campaigns, and then if any exist, making a second call
    # to fetch the first campaign's details, reusing the same TCP connection.
    with requests.Session() as session:
        print("Fetching campaigns...")
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data and 'data' in data and len(data['data']) > 0:
            print(f"Found {len(data['data'])} campaigns.")

            # Demonstrate connection reuse
            first_campaign_id = data['data'][0]['id']
            print(f"Fetching details for campaign {first_campaign_id} reusing the connection...")

            url = f"https://graph.facebook.com/v19.0/{first_campaign_id}"
            params = {
                'access_token': ACCESS_TOKEN,
                'fields': 'name,objective,status'
            }
            try:
                # The session will reuse the underlying TCP connection established by get_campaigns()
                response = session.get(url, params=params, timeout=10)
                if response.status_code == 200:
                    print("Successfully fetched campaign details.")
            except requests.exceptions.RequestException as e:
                print(f"Network error occurred: {e}")
