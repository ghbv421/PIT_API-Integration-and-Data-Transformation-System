from django.urls import path
from .views import ActorSummaryView

urlpatterns = [
    # Remove 'api/' from here because it's already in the main urls.py
    path('v1/actor-summary/', ActorSummaryView.as_view(), name='actor-summary-v1'),
]