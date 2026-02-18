import os
import requests
import json

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

def get_campaigns(ad_account_id, access_token, session=None):
    """
    Fetches active campaigns for a given Ad Account.

    Args:
        ad_account_id (str): The ID of the ad account (e.g., "act_123").
        access_token (str): The Meta Graph API access token.
        session (requests.Session, optional): A requests session to reuse connections.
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
    
    try:
        if session:
            response = session.get(url, params=params, timeout=10)
        else:
            response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            print(f"Error: {response.status_code}")
            print(response.text)
            return None

        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    # Example usage with a session for performance
    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(json.dumps(data, indent=2))
