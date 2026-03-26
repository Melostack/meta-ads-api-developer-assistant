import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account, paginating through all results.
    Optionally accepts a requests.Session() object for connection pooling across pages.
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
    
    while url:
        try:
            if session:
                response = session.get(url, params=params if url == f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns" else None, timeout=10)
            else:
                response = requests.get(url, params=params if url == f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns" else None, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                return None

            data = response.json()
            all_campaigns.extend(data.get('data', []))

            # Check for pagination next link
            paging = data.get('paging', {})
            url = paging.get('next')
            # Params are included in the 'next' URL from Meta API, so we set params=None on subsequent requests
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return None

    return {'data': all_campaigns}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # Use a session for connection pooling to improve performance
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(json.dumps(data, indent=2))
