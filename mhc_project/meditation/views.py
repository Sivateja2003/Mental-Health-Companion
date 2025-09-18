from django.shortcuts import render
from .models import Session
from django.utils import timezone
from django.contrib.auth.decorators import login_required

def breathing_exercise(request):
    return render(request, 'meditation/breathing.html')

def meditation_library(request):
    return render(request, 'meditation/library.html')

@login_required
def complete_session(request, session_type):
    Session.objects.create(user=request.user, session_type=session_type)
    return JsonResponse({'status': 'completed'})
