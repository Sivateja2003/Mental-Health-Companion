from django.urls import path
from . import views
from .views import log_mood, mood_history

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/log-mood/', log_mood, name='log_mood'),
    path('dashboard/mood-data/', views.mood_data, name='mood_data'),
    path('dashboard/mood-history/', mood_history, name='mood_history'),
]
