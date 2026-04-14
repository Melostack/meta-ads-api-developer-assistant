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
    url = f"https://graph.facebook.com/v19.0/{ad_account_id}/campaigns"
    
    params = {
        'access_token': access_token,
        'fields': 'name,status,objective,effective_status',
        'filtering': json.dumps([
            {'field': 'effective_status', 'operator': 'IN', 'value': ['ACTIVE', 'PAUSED']}
        ]),
        'limit': 100  # Increased limit to reduce pagination overhead
    }
    
    all_campaigns = []
    
    while url:
        try:
            # Use connection pooling if session is provided
            response = session.get(url, params=params, timeout=10) if session else requests.get(url, params=params, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                break

            data = response.json()
            campaigns = data.get('data', [])
            all_campaigns.extend(campaigns)

            # Check for next page
            url = data.get('paging', {}).get('next')
            # Clear params for subsequent requests as the 'next' URL already contains them
            params = None

        except requests.exceptions.RequestException as e:
            print("Network error occurred.")
            if getattr(e, 'response', None) is not None:
                print(e.response.text)
            break
        
    return {'data': all_campaigns}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # Using a Session context manager ensures connection pooling across paginated requests
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data and data.get('data'):
            print(json.dumps(data, indent=2))
            print(f"\nTotal campaigns fetched: {len(data['data'])}")
