import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account, with automatic pagination
    and optional connection pooling.
    """
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100
    }
    
    all_results = []
    
    try:
        while url:
            if session:
                response = session.get(url, params=params, timeout=10)
            else:
                response = requests.get(url, params=params, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                return None if not all_results else {'data': all_results}

            data = response.json()
            if 'data' in data:
                all_results.extend(data['data'])

            # Pagination
            url = data.get('paging', {}).get('next')
            params = None # The next URL already contains all query parameters

    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
        if getattr(e, 'response', None) is not None:
            print(e.response.text)
        return None if not all_results else {'data': all_results}
        
    return {'data': all_results}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN)
    if data:
        print(json.dumps(data, indent=2))
