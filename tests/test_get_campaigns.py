import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the project root to the python path so we can import examples
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from examples.python.get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):

    @patch('examples.python.get_campaigns.requests.get')
    def test_get_campaigns_success(self, mock_get):
        # Mock successful response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': [{'id': '123', 'name': 'Test Campaign'}]}
        mock_get.return_value = mock_response

        ad_account_id = 'act_123'
        access_token = 'token'

        result = get_campaigns(ad_account_id, access_token)

        self.assertIsNotNone(result)
        self.assertEqual(result['data'][0]['id'], '123')

        # Verify call arguments
        args, kwargs = mock_get.call_args
        self.assertIn('params', kwargs)
        self.assertEqual(kwargs['params']['limit'], 100) # Updated implementation

    def test_get_campaigns_with_session(self):
        # Verify session is used if provided
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        get_campaigns('act_123', 'token', session=mock_session)

        mock_session.get.assert_called_once()
        # Verify limit is 100 in session call too
        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['params']['limit'], 100)

    @patch('examples.python.get_campaigns.requests.get')
    def test_get_campaigns_failure(self, mock_get):
        # Mock failure response
        mock_response = MagicMock()
        mock_response.status_code = 400
        mock_response.text = 'Error'
        mock_get.return_value = mock_response

        result = get_campaigns('act_123', 'token')

        self.assertIsNone(result)

if __name__ == '__main__':
    unittest.main()
