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
            {
                'field': 'effective_status',
                'operator': 'IN',
                'value': ['ACTIVE', 'PAUSED']
            }
        ]),
        'limit': 100  # Increased limit to reduce pagination overhead
    }

    # Use provided session or create a temporary one
    should_close_session = False
    if session is None:
        session = requests.Session()
        should_close_session = True

    try:
        # Added timeout to prevent hanging
        response = session.get(url, params=params, timeout=10)

        if response.status_code != 200:
            print(f"Error: {response.status_code}")
            print(response.text)
            return None

        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None
    finally:
        if should_close_session:
            session.close()


if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")

    data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN)
    if data:
        print(json.dumps(data, indent=2))
