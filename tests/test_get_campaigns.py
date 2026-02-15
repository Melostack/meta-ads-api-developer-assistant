import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add examples/python to sys.path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'examples', 'python'))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('requests.get')
    def test_get_campaigns_defaults(self, mock_get):
        # Setup mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response

        # Call function without session
        get_campaigns('act_123', 'token_123')

        # Verify requests.get was called
        mock_get.assert_called_once()

        # Verify arguments
        args, kwargs = mock_get.call_args
        self.assertEqual(args[0], 'https://graph.facebook.com/v19.0/act_123/campaigns')
        self.assertEqual(kwargs['params']['limit'], 100)  # Check INCREASED limit
        self.assertIn('access_token', kwargs['params'])

    def test_get_campaigns_with_session(self):
        # Mock session object
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call function with session
        get_campaigns('act_123', 'token_123', session=mock_session)

        # Verify session.get was called
        mock_session.get.assert_called_once()

        # Verify arguments
        args, kwargs = mock_session.get.call_args
        self.assertEqual(args[0], 'https://graph.facebook.com/v19.0/act_123/campaigns')
        self.assertEqual(kwargs['params']['limit'], 100)

if __name__ == '__main__':
    unittest.main()
