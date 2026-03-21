from django.test import TestCase
from unittest.mock import patch, Mock

class ActorApiTest(TestCase):

    @patch('movieactorsapp.services.requests.get')  # ✅ FIXED PATH
    def test_actor_integration_success(self, mock_get):

        # First API call (search)
        mock_search_response = Mock()
        mock_search_response.status_code = 200
        mock_search_response.raise_for_status = Mock()
        mock_search_response.json.return_value = {
            'results': [{'id': 1, 'name': 'Tom Hanks'}]
        }

        # Second API call (credits)
        mock_credits_response = Mock()
        mock_credits_response.status_code = 200
        mock_credits_response.raise_for_status = Mock()
        mock_credits_response.json.return_value = {
            'cast': [
                {
                    'title': 'Big',
                    'vote_average': 8.0,
                    'release_date': '1988-01-01'
                }
            ]
        }

        # Return responses in order
        mock_get.side_effect = [mock_search_response, mock_credits_response]

        response = self.client.get('/api/v1/actor-summary/?name=Tom Hanks')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['actor_name'], 'Tom Hanks')