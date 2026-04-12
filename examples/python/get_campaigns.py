import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    Optimized to use connection pooling and handle pagination.
    """
    base_url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100  # Increased limit for fewer API calls during pagination
    }
    
    all_campaigns = []
    url = base_url

    while url:
        try:
            # Use session for connection pooling if provided
            response = session.get(url, params=params, timeout=10) if session else requests.get(url, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            if 'data' in data:
                all_campaigns.extend(data['data'])

            # Pagination handling
            paging = data.get('paging', {})
            next_url = paging.get('next')

            if next_url:
                url = next_url
                # After the first request, the next_url already contains all params
                params = None
            else:
                url = None

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            if getattr(e, 'response', None) is not None:
                print(f"API Error Response: {e.response.text}")
            return None
        
    return {'data': all_campaigns}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # Use requests.Session() to enable connection pooling
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(json.dumps(data, indent=2))
