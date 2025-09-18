from django.urls import path
from . import views

urlpatterns = [
    path('', views.journal_entry, name='journal_entry'),
    path('history/', views.journal_history, name='journal_history'),
    path('edit/<int:entry_id>/', views.edit_entry, name='edit_entry'),
    path('delete/<int:entry_id>/', views.delete_entry, name='delete_entry'),
]
