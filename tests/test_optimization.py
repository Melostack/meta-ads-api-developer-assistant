import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add examples/python to path so we can import the script
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'examples', 'python'))

import get_campaigns

class TestGetCampaignsOptimization(unittest.TestCase):
    @patch('requests.Session')
    def test_get_campaigns_internal_session(self, mock_session_cls):
        # Setup mock session instance
        mock_session = mock_session_cls.return_value
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call the function without session
        get_campaigns.get_campaigns('act_123', 'token_123')

        # Verify internal session was created
        mock_session_cls.assert_called_once()

        # Verify get called on session
        mock_session.get.assert_called_once()
        args, kwargs = mock_session.get.call_args
        self.assertIn('params', kwargs)
        params = kwargs['params']

        # Check optimization: limit increased to 100
        self.assertEqual(params['limit'], 100, "Expected limit to be 100")

        # Check optimization: timeout added
        self.assertEqual(kwargs['timeout'], 10, "Expected timeout to be 10s")

    def test_get_campaigns_custom_session(self):
        # Setup custom mock session
        mock_session = MagicMock()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_session.get.return_value = mock_response

        # Call the function with custom session
        get_campaigns.get_campaigns('act_123', 'token_123', session=mock_session)

        # Verify get called on custom session
        mock_session.get.assert_called_once()
        args, kwargs = mock_session.get.call_args
        params = kwargs['params']

        # Check optimizations present
        self.assertEqual(params['limit'], 100)
        self.assertEqual(kwargs['timeout'], 10)

if __name__ == '__main__':
    unittest.main()
