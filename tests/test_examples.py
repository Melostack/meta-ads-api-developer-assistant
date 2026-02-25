import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Ensure we can import from examples/python
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'examples', 'python'))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('requests.get')
    def test_get_campaigns_defaults(self, mock_get):
        """Test default behavior: limit=100, timeout=10, uses requests.get"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response

        # Call with minimal args
        get_campaigns('act_123', 'access_token')

        # Check call arguments
        self.assertTrue(mock_get.called)
        args, kwargs = mock_get.call_args

        # Verify URL
        self.assertIn('act_123/campaigns', args[0])

        # Verify params
        params = kwargs.get('params', {})
        self.assertEqual(params['limit'], 100)
        self.assertEqual(kwargs.get('timeout'), 10)

    def test_get_campaigns_with_session(self):
        """Test with passed session: uses session.get"""
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        get_campaigns('act_123', 'access_token', session=mock_session)

        self.assertTrue(mock_session.get.called)
        args, kwargs = mock_session.get.call_args

        # Verify params
        params = kwargs.get('params', {})
        self.assertEqual(params['limit'], 100)
        self.assertEqual(kwargs.get('timeout'), 10)

if __name__ == '__main__':
    unittest.main()
