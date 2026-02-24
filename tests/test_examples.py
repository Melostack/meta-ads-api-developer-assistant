import unittest
import sys
import os
import requests
from unittest.mock import patch, Mock

# Add examples/python to sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '../examples/python'))
from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('requests.get')
    def test_get_campaigns_basic(self, mock_get):
        # Mock response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response

        # Call function
        result = get_campaigns('act_123', 'token_abc')

        # Assertions
        self.assertEqual(result, {'data': []})
        mock_get.assert_called_once()
        args, kwargs = mock_get.call_args
        self.assertEqual(args[0], 'https://graph.facebook.com/v19.0/act_123/campaigns')
        self.assertEqual(kwargs['params']['access_token'], 'token_abc')
        self.assertEqual(kwargs['params']['limit'], 100) # Verify updated limit
        self.assertEqual(kwargs['timeout'], 10) # Verify timeout

    def test_get_campaigns_with_session(self):
        # Mock session
        mock_session = Mock()
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call function with session
        result = get_campaigns('act_123', 'token_abc', session=mock_session)

        # Assertions
        self.assertEqual(result, {'data': []})
        mock_session.get.assert_called_once()
        args, kwargs = mock_session.get.call_args
        self.assertEqual(args[0], 'https://graph.facebook.com/v19.0/act_123/campaigns')
        self.assertEqual(kwargs['params']['limit'], 100)
        self.assertEqual(kwargs['timeout'], 10)

if __name__ == '__main__':
    unittest.main()
