import os
import requests
import json
import time

# Meta Ads API - Basic Campaign Fetch Example
# This uses the direct Graph API via requests for maximum compatibility.

# PERFORMANCE OPTIMIZATION:
# Using a connection pooling with requests.Session() to persist the TCP connection
# across multiple paginated requests. This reduces latency by avoiding the repeated
# SSL/TLS handshakes and TCP setups for each page of results.
# Expected impact: Reduced network overhead and faster retrieval of multi-page results.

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
    
    all_results = []
    
    while url:
        try:
            # Reusing the existing session if passed
            response = session.get(url, params=params, timeout=10) if session else requests.get(url, params=params, timeout=10)

            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                print(response.text)
                if not all_results:
                    return None
                break

            data = response.json()
            all_results.extend(data.get('data', []))

            url = data.get('paging', {}).get('next')
            params = None  # Clear params as they are included in the 'next' URL

        except requests.exceptions.RequestException as e:
            print(f"Request Error: {e}")
            if getattr(e, 'response', None) is not None:
                print(e.response.text)
            if not all_results:
                return None
            break

    return {'data': all_results}

if __name__ == "__main__":
    # In a real scenario, these would be environment variables or arguments
    ACCESS_TOKEN = os.environ.get("META_ACCESS_TOKEN", "YOUR_TOKEN_HERE")
    AD_ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "act_YOUR_ACCOUNT_ID")
    
    start_time = time.time()

    with requests.Session() as session:
        data = get_campaigns(AD_ACCOUNT_ID, ACCESS_TOKEN, session=session)
        if data:
            print(f"Total campaigns fetched: {len(data['data'])}")

    elapsed_time = time.time() - start_time
    print(f"Time taken: {elapsed_time:.2f} seconds")
