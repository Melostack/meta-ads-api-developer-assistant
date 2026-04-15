import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
    Optimized with pagination, connection pooling, and error handling.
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
    
    all_campaigns = []
    
    while url:
        try:
            # Use conditional session and explicit 10s timeout
            response = session.get(url, params=params, timeout=10) if session else requests.get(url, params=params, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                break

            data = response.json()
            if 'data' in data:
                all_campaigns.extend(data['data'])

            # Pagination setup
            next_url = data.get('paging', {}).get('next')
            if next_url:
                url = next_url
                params = None # Crucial: Clear params as they are baked into the next_url
            else:
                url = None

        except requests.exceptions.RequestException as e:
            print(f"Network error occurred: {e}")
            if getattr(e, 'response', None) is not None:
                print(f"API Error Response: {e.response.text}")
            # If we fail on the very first request, return None to match original behavior
            if not all_campaigns:
                return None
            break

    # Reconstruct data structure to match original return shape
    # If the original non-paginated code successfully fetched data, it returned response.json().
    # Here we simulate that by wrapping the aggregated list in a dict.
    # If all_campaigns is empty, but we didn't error, we return an empty data array.
    return {"data": all_campaigns}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # ⚡ Bolt Optimization: Pass a requests session for connection pooling across pagination
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data and 'data' in data:
            print(f"Fetched {len(data['data'])} campaigns.")
            # print(json.dumps(data, indent=2))
