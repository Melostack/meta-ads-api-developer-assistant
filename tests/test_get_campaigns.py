import unittest
from unittest.mock import MagicMock, patch
import json
import sys
import os

# Add examples/python to path so we can import get_campaigns
sys.path.append(os.path.join(os.path.dirname(__file__), '../examples/python'))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('requests.get')
    def test_get_campaigns_calls_api(self, mock_get):
        # Setup mock
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response

        # Call function
        result = get_campaigns('act_123', 'token')

        # Assertions
        self.assertEqual(result, {'data': []})
        mock_get.assert_called_once()
        args, kwargs = mock_get.call_args
        # We verify that 'limit' is present in params
        self.assertIn('limit', kwargs['params'])
        # Optimization: limit should be 100
        self.assertEqual(kwargs['params']['limit'], 100)

    def test_get_campaigns_uses_session(self):
        # Setup mock session
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call function with session
        result = get_campaigns('act_123', 'token', session=mock_session)

        # Assertions
        self.assertEqual(result, {'data': []})
        mock_session.get.assert_called_once()
        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['params']['limit'], 100)

if __name__ == '__main__':
    unittest.main()
