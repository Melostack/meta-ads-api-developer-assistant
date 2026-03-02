import unittest
from unittest.mock import patch, MagicMock
import sys
import os
import requests

# Append examples/python to sys.path so we can import get_campaigns
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'examples', 'python'))
from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):

    @patch('get_campaigns.requests.get')
    def test_get_campaigns_without_session(self, mock_get):
        # Mock the response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": [{"id": "123", "name": "Test Campaign"}]}
        mock_get.return_value = mock_response

        # Call the function
        result = get_campaigns("act_123", "test_token")

        # Verify result
        self.assertEqual(result, {"data": [{"id": "123", "name": "Test Campaign"}]})

        # Verify requests.get was called with the correct parameters
        mock_get.assert_called_once()
        args, kwargs = mock_get.call_args
        self.assertEqual(kwargs['timeout'], 10)
        self.assertEqual(kwargs['params']['limit'], 100)
        self.assertEqual(kwargs['params']['access_token'], "test_token")

    @patch('requests.Session')
    def test_get_campaigns_with_session(self, mock_session_cls):
        # Setup mock session and response
        mock_session = mock_session_cls.return_value
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": [{"id": "456", "name": "Session Campaign"}]}
        mock_session.get.return_value = mock_response

        # Call the function with session
        result = get_campaigns("act_123", "test_token", session=mock_session)

        # Verify result
        self.assertEqual(result, {"data": [{"id": "456", "name": "Session Campaign"}]})

        # Verify session.get was called
        mock_session.get.assert_called_once()
        args, kwargs = mock_session.get.call_args
        self.assertEqual(kwargs['timeout'], 10)
        self.assertEqual(kwargs['params']['limit'], 100)

    @patch('get_campaigns.requests.get')
    def test_get_campaigns_handles_network_error(self, mock_get):
        # Setup mock to raise RequestException
        mock_get.side_effect = requests.exceptions.RequestException("Connection error")

        # Call the function
        result = get_campaigns("act_123", "test_token")

        # Verify result is None
        self.assertIsNone(result)

    @patch('get_campaigns.requests.get')
    def test_get_campaigns_handles_bad_status(self, mock_get):
        # Mock a bad status code response
        mock_response = MagicMock()
        mock_response.status_code = 400
        mock_response.text = "Bad Request"
        mock_get.return_value = mock_response

        # Call the function
        result = get_campaigns("act_123", "test_token")

        # Verify result is None
        self.assertIsNone(result)

if __name__ == '__main__':
    unittest.main()
