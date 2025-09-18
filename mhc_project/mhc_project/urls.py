from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')), # Landing page
    path('accounts/', include('accounts.urls')), # User accounts (login, register, logout)
    path('', include('dashboard.urls')), # Dashboard (user activities, streaks, etc.)
    path('ai_chat/', include('ai_chat.urls')),
    path('journal/', include('journal.urls')),
    path('meditation/', include('meditation.urls')),
    path('resources/', include('resources.urls')),
    path('gamification/', include('gamification.urls')),
    path('custom_sessions/', include('custom_sessions.urls'))
]
