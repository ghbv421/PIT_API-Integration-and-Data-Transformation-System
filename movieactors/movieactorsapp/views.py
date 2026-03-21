from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import get_actor_movie_data

class ActorSummaryView(APIView):
    """
    Unified Endpoint for Actor and Movie data.
    """
    def get(self, request):
        actor_name = request.query_params.get('name')

        # Error Handling: Invalid Input (400)
        if not actor_name:
            return Response(
                {"error": "Missing required parameter: name"}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        data, error = get_actor_movie_data(actor_name)

        # Error Handling: Missing Data or External Failure
        if error:
            status_code = status.HTTP_404_NOT_FOUND if "not found" in error else status.HTTP_502_BAD_GATEWAY
            return Response({"error": error}, status=status_code)

        # Successful Response (200)
        return Response(data, status=status.HTTP_200_OK)