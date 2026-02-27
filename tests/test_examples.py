import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add examples directory to path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'examples', 'python'))

from get_campaigns import get_campaigns

class TestGetCampaigns(unittest.TestCase):
    @patch('requests.get')
    def test_get_campaigns_limit(self, mock_get):
        # Setup mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response

        # Call the function
        get_campaigns('act_123', 'token')

        # Check if called with correct limit
        # Get the actual call arguments
        args, kwargs = mock_get.call_args
        params = kwargs['params']

        # Optimized limit is 100
        self.assertEqual(params['limit'], 100, "Limit should be optimized to 100")

if __name__ == '__main__':
    unittest.main()
