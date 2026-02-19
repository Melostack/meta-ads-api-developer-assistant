import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Adjust path to import get_campaigns
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'examples', 'python'))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('get_campaigns.requests.get')
    def test_get_campaigns_limit(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": []}
        mock_get.return_value = mock_response

        get_campaigns("act_123", "token")

        # Check that requests.get was called
        self.assertTrue(mock_get.called)

        # Check params
        args, kwargs = mock_get.call_args
        params = kwargs.get('params', {})

        # Verify default limit is 100
        self.assertEqual(params.get('limit'), 100)

        # Verify timeout is set to 10
        self.assertEqual(kwargs.get('timeout'), 10)

    def test_get_campaigns_with_session(self):
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": []}
        mock_session.get.return_value = mock_response

        get_campaigns("act_123", "token", session=mock_session)

        # Check that session.get was called
        self.assertTrue(mock_session.get.called)

        # Check params
        args, kwargs = mock_session.get.call_args
        params = kwargs.get('params', {})

        # Verify limit is 100
        self.assertEqual(params.get('limit'), 100)

        # Verify timeout is 10
        self.assertEqual(kwargs.get('timeout'), 10)

if __name__ == '__main__':
    unittest.main()
