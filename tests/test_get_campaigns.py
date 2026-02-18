import unittest
from unittest.mock import patch, Mock
import sys
import os

# Add examples/python to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../examples/python')))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('requests.get')
    def test_default_limit_is_optimized(self, mock_get):
        """Verify the limit parameter is set to 100 in default behavior."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response

        get_campaigns('act_123', 'token')

        args, kwargs = mock_get.call_args
        self.assertEqual(kwargs['params']['limit'], 100, "Expected limit to be 100")
        self.assertEqual(kwargs['timeout'], 10, "Expected timeout to be 10")

    @patch('requests.Session')
    def test_session_usage(self, mock_session_cls):
        """Verify that a passed session is used."""
        mock_session = Mock()
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call with session
        get_campaigns('act_123', 'token', session=mock_session)

        # Verify session.get was called
        mock_session.get.assert_called_once()
        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['params']['limit'], 100, "Expected limit to be 100")
        self.assertEqual(kwargs['timeout'], 10, "Expected timeout to be 10")

if __name__ == '__main__':
    unittest.main()
