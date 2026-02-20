import unittest
from unittest.mock import MagicMock, patch
import sys
import os

# Add examples/python to path so we can import get_campaigns
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'examples', 'python'))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    def test_get_campaigns_uses_provided_session(self):
        # Mock session
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call function with mock session
        ad_account_id = "act_123"
        access_token = "token_123"
        get_campaigns(ad_account_id, access_token, session=mock_session)

        # Verify session.get was called
        mock_session.get.assert_called_once()

        # Verify arguments passed to session.get
        args, kwargs = mock_session.get.call_args
        url = args[0]
        self.assertIn(f"/{ad_account_id}/campaigns", url)

        # Verify optimizations
        self.assertEqual(kwargs['timeout'], 10, "Timeout should be set to 10 seconds")
        self.assertEqual(kwargs['params']['limit'], 100, "Limit should be increased to 100")

    @patch('requests.get')
    def test_get_campaigns_uses_requests_get_if_no_session(self, mock_get):
        # Mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response

        # Call function without session
        ad_account_id = "act_456"
        access_token = "token_456"
        get_campaigns(ad_account_id, access_token)

        # Verify requests.get was called
        mock_get.assert_called_once()

        # Verify optimizations
        args, kwargs = mock_get.call_args
        self.assertEqual(kwargs['timeout'], 10, "Timeout should be set to 10 seconds")
        self.assertEqual(kwargs['params']['limit'], 100, "Limit should be increased to 100")

if __name__ == '__main__':
    unittest.main()
