import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add examples/python to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../examples/python')))

try:
    from get_campaigns import get_campaigns
except ImportError:
    get_campaigns = None

class TestGetCampaigns(unittest.TestCase):
    def setUp(self):
        if get_campaigns is None:
            self.skipTest("get_campaigns module could not be imported")

    def test_get_campaigns_accepts_session(self):
        """Test that get_campaigns accepts a session argument and uses it."""
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        try:
            get_campaigns('act_123', 'token', session=mock_session)
        except TypeError:
            self.fail("get_campaigns() raised TypeError unexpectedly! It should accept 'session' argument.")

        # Verify session.get was called
        mock_session.get.assert_called_once()

        # Verify optimization: limit=100 and timeout=10
        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['params']['limit'], 100, "Limit should be increased to 100")
        self.assertEqual(kwargs.get('timeout'), 10, "Timeout should be set to 10 seconds")

    @patch('get_campaigns.requests.Session')
    def test_get_campaigns_creates_internal_session(self, mock_session_cls):
        """Test that get_campaigns creates a session internally if not provided."""
        mock_session = mock_session_cls.return_value
        mock_session.__enter__.return_value = mock_session
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call without session
        get_campaigns('act_123', 'token')

        # Verify Session() was called
        mock_session_cls.assert_called()

        # Verify get was called on the internal session
        mock_session.get.assert_called_once()
        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['params']['limit'], 100, "Limit should be increased to 100")
        self.assertEqual(kwargs.get('timeout'), 10, "Timeout should be set to 10 seconds")

if __name__ == '__main__':
    unittest.main()
