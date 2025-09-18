from django.shortcuts import render
from custom_sessions.models import Session

def landing_page(request):
    return render(request, 'home/landing.html')

def dashboard_view(request):
    session_count = Session.objects.filter(user=request.user).count()
    breathing_count = Session.objects.filter(user=request.user, session_type='breathing').count()
    meditation_count = Session.objects.filter(user=request.user, session_type='meditation').count()

    context = {
        'session_count': session_count,
        'breathing_count': breathing_count,
        'meditation_count': meditation_count,
    }

    return render(request, 'home/dashboard.html', context)
