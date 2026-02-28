import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches all active campaigns for a given Ad Account by paginating through results.
    Optionally accepts a requests.Session() to enable connection pooling.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        # ⚡ Bolt Optimization: Increased limit to 100 to reduce pagination API overhead
        'limit': 100
    }
    
    req_func = session.get if session else requests.get
    all_campaigns = []
    
    try:
        while url:
            # ⚡ Bolt Optimization: Added a reasonable timeout to prevent indefinite hanging
            response = req_func(url, params=params, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                return {'data': all_campaigns} if all_campaigns else None

            data = response.json()
            all_campaigns.extend(data.get('data', []))

            # Check for next page
            paging = data.get('paging', {})
            url = paging.get('next')
            # The next URL already contains the necessary parameters
            params = None

    except requests.exceptions.RequestException as e:
        print(f"Network error occurred: {e}")
        return {'data': all_campaigns} if all_campaigns else None
        
    return {'data': all_campaigns}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # ⚡ Bolt Optimization: Utilizing connection pooling via requests.Session()
    # This keeps the TCP connection alive across multiple paginated requests
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(json.dumps(data, indent=2))
            print(f"Total campaigns fetched: {len(data.get('data', []))}")
