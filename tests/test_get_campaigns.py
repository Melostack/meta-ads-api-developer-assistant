import unittest
import sys
import os
import json
from unittest.mock import MagicMock, patch, call

# Add examples/python to path so we can import get_campaigns
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../examples/python')))

from get_campaigns import get_campaigns, get_all_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('requests.Session')
    def test_get_campaigns_legacy(self, mock_session_cls):
        # Mock session and response
        mock_session = mock_session_cls.return_value
        mock_session.__enter__.return_value = mock_session

        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "data": [
                {"id": "1", "name": "Campaign 1"},
                {"id": "2", "name": "Campaign 2"}
            ]
        }
        mock_session.get.return_value = mock_response

        # Call function
        result = get_campaigns("act_123", "token")

        # Verify it returns a dict (legacy behavior)
        self.assertIsInstance(result, dict)
        self.assertEqual(len(result['data']), 2)

        mock_session.get.assert_called_once()

    @patch('requests.Session')
    def test_get_all_campaigns_pagination(self, mock_session_cls):
        # Mock session
        mock_session = mock_session_cls.return_value
        mock_session.__enter__.return_value = mock_session

        # Mock responses for two pages
        page1 = MagicMock()
        page1.status_code = 200
        page1.json.return_value = {
            "data": [{"id": "1", "name": "Page 1 Item"}],
            "paging": {"next": "http://next-page-url"}
        }

        page2 = MagicMock()
        page2.status_code = 200
        page2.json.return_value = {
            "data": [{"id": "2", "name": "Page 2 Item"}],
            "paging": {} # No more pages
        }

        mock_session.get.side_effect = [page1, page2]

        # Call function
        generator = get_all_campaigns("act_123", "token")
        results = list(generator)

        # Verify
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['name'], "Page 1 Item")
        self.assertEqual(results[1]['name'], "Page 2 Item")

        # Verify calls
        self.assertEqual(mock_session.get.call_count, 2)

        # Check first call
        args1, kwargs1 = mock_session.get.call_args_list[0]
        self.assertIn("https://graph.facebook.com/v19.0/act_123/campaigns", args1[0])

        # Check second call
        args2, kwargs2 = mock_session.get.call_args_list[1]
        self.assertEqual(args2[0], "http://next-page-url")

if __name__ == '__main__':
    unittest.main()
