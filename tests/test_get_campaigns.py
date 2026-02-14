import unittest
from unittest.mock import MagicMock, patch
import sys
import os

# Add examples/python to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../examples/python')))

# We need to import requests inside the test file or mock it properly before import if it's used at module level
# But get_campaigns imports requests at module level.
# We can just import get_campaigns normally.

try:
    from get_campaigns import get_campaigns
except ImportError:
    # Handle case where imports might fail due to environment issues,
    # though we installed dependencies.
    get_campaigns = None

class TestGetCampaigns(unittest.TestCase):
    def setUp(self):
        if get_campaigns is None:
            self.skipTest("Could not import get_campaigns")

    @patch('get_campaigns.requests')
    def test_get_campaigns_uses_requests_by_default(self, mock_requests):
        """Test that get_campaigns uses requests.get when no session is provided."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_requests.get.return_value = mock_response

        get_campaigns('act_123', 'token')

        mock_requests.get.assert_called_once()

    def test_get_campaigns_uses_session_if_provided(self):
        """Test that get_campaigns uses session.get when a session is provided."""
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # This call is expected to fail initially because get_campaigns
        # doesn't accept a session argument yet.
        try:
            get_campaigns('act_123', 'token', session=mock_session)
        except TypeError:
            self.fail("get_campaigns does not accept 'session' argument yet")

        mock_session.get.assert_called_once()

if __name__ == '__main__':
    unittest.main()
