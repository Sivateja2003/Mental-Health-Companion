from django.urls import path
from . import views

urlpatterns = [
    path('breathing/', views.breathing_exercise, name='breathing_exercise'),
    path('library/', views.meditation_library, name='meditation_library'),
]
