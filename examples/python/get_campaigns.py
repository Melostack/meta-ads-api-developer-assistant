import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    ⚡ Bolt: Handles pagination and supports optional session for connection pooling,
    which actually reduces TCP handshakes across multiple API requests.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100 # Increased limit to 100 to reduce pagination overhead
    }
    
    all_campaigns = []
    
    try:
        while url:
            # Use connection pooling if session is provided to reduce TCP handshakes
            response = session.get(url, params=params, timeout=10) if session else requests.get(url, params=params, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                return all_campaigns if all_campaigns else None

            data = response.json()
            if 'data' in data:
                all_campaigns.extend(data['data'])

            # Pagination handling
            paging = data.get('paging', {})
            url = paging.get('next')
            # Clear params after first request as the 'next' url already contains them
            if url:
                params = None

        return {'data': all_campaigns}
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        return all_campaigns if all_campaigns else None

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # ⚡ Bolt: Use a session for connection pooling across paginated requests
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data and 'data' in data:
            print(f"Fetched {len(data['data'])} campaigns.")
            # print(json.dumps(data, indent=2))
