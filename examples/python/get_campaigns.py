import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.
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
            # ⚡ Use session.get() if session is provided to pool connections across pagination requests
            # ⚡ Add timeout=10 to prevent indefinite hanging
            response = session.get(url, params=params, timeout=10) if session else requests.get(url, params=params, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                return None if not all_campaigns else {"data": all_campaigns}

            data = response.json()
            if "data" in data:
                all_campaigns.extend(data["data"])

            # Handle pagination
            url = data.get("paging", {}).get("next")
            # Clear params after first request since the next url contains them
            if url:
                params = None

        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            if getattr(e, 'response', None) is not None:
                print(e.response.text)
            return None if not all_campaigns else {"data": all_campaigns}
        
    return {"data": all_campaigns}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # ⚡ Use a session context manager to pool connections if making multiple requests/pagination
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(json.dumps(data, indent=2))
