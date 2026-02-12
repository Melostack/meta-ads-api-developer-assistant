import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token):
    """
    Fetches active campaigns for a given Ad Account (First page only).
    Returns the raw JSON response containing 'data' and 'paging'.

    This function is maintained for backward compatibility.
    For fetching all campaigns efficiently, use get_all_campaigns().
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
    
    # Use a session to reuse TCP connections (good practice even for single request)
    with requests.Session() as session:
        response = session.get(url, params=params)
        
        if response.status_code != 200:
            print(f"Error: {response.status_code}")
            print(response.text)
            return None

        return response.json()

def get_all_campaigns(ad_account_id, access_token):
    """
    Fetches ALL active campaigns for a given Ad Account using pagination.
    Yields individual campaign objects.

    This implementation is more memory efficient as it yields items one by one
    instead of loading everything into a list, and uses a reused session for
    faster subsequent requests.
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

    # Use a session to reuse TCP connections for better performance across pages
    with requests.Session() as session:
        while True:
            try:
                response = session.get(url, params=params)

                if response.status_code != 200:
                    print(f"Error fetching page: {response.status_code}")
                    print(response.text)
                    response.raise_for_status()
                    return

                data = response.json()

                if 'data' in data:
                    for campaign in data['data']:
                        yield campaign

                # Check for pagination
                if 'paging' in data and 'next' in data['paging']:
                    url = data['paging']['next']
                    params = None  # URL already contains params
                else:
                    break
            except requests.exceptions.RequestException as e:
                print(f"Request failed: {e}")
                raise

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    print(f"Fetching campaigns for {AD_ACCOUNT_ID}...")
    try:
        # Using the efficient generator function
        count = 0
        for campaign in get_all_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN):
            print(json.dumps(campaign, indent=2))
            count += 1
        print(f"Total campaigns fetched: {count}")
    except Exception as e:
        print(f"An error occurred: {e}")
