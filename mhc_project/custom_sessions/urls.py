from django.urls import path
from . import views

urlpatterns = [
    path('log/', views.log_session, name='log_session'),
]
