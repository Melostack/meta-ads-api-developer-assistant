import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add examples/python to path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'examples', 'python'))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('get_campaigns.requests.Session')
    def test_get_campaigns_internal_session(self, mock_session_cls):
        # Case 1: No session provided
        mock_session = mock_session_cls.return_value
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        get_campaigns('act_123', 'token')

        # Verify internal session creation and usage
        mock_session_cls.assert_called_once()
        mock_session.get.assert_called_once()
        mock_session.close.assert_called_once()

        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['params']['limit'], 100)
        self.assertEqual(kwargs['timeout'], 10)

    def test_get_campaigns_external_session(self):
        # Case 2: Session provided
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        get_campaigns('act_123', 'token', session=mock_session)

        # Verify external session usage
        mock_session.get.assert_called_once()

        # Verify session is NOT closed by the function
        mock_session.close.assert_not_called()

        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['params']['limit'], 100)
        self.assertEqual(kwargs['timeout'], 10)

if __name__ == '__main__':
    unittest.main()
