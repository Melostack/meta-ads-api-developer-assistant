import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    Implements pagination and connection pooling for performance.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100 # Increased limit for performance optimization
    }
    
    all_campaigns = []
    
    while url:
        try:
            response = session.get(url, params=params, timeout=10) if session else requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            if 'data' in data:
                all_campaigns.extend(data['data'])

            # Check for next page
            paging = data.get('paging', {})
            url = paging.get('next')
            params = None # Clear params for subsequent requests as 'next' URL already includes them

        except requests.exceptions.RequestException as e:
            print(f"Error fetching campaigns: {e}")
            if getattr(e, 'response', None) is not None:
                print(e.response.text)
            break

    return {'data': all_campaigns}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data and data.get('data'):
            print(json.dumps(data, indent=2))
