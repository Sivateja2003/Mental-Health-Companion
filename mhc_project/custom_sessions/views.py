from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import Session

@login_required
def log_session(request):
    if request.method == 'POST':
        session_type = request.POST.get('session_type')
        if session_type in ['breathing', 'meditation']:
            Session.objects.create(user=request.user, session_type=session_type)
    return redirect('dashboard')  # or wherever you want
