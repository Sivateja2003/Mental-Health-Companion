from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import MoodEntry
from journal.models import JournalEntry
from django.views.decorators.csrf import csrf_exempt
import json
from django.http import JsonResponse
from datetime import date
from django.utils.timezone import now, timedelta, timezone, localdate
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

@login_required
def dashboard(request):
    mood_message = request.session.pop('mood_message', None)
    mood_data = MoodEntry.objects.filter(user=request.user).order_by('timestamp')  # Fetch all mood entries
    labels = [entry.timestamp.strftime('%b %d') for entry in mood_data]  # Generate labels for all entries
    values = [mood_to_numeric(entry.mood) for entry in mood_data]  # Generate values for all entries
    streak = calculate_streak(request.user)
    journal_entries = JournalEntry.objects.filter(user=request.user).order_by('-created_at')[:5]

    recent_activities = sorted(
        list(mood_data) + list(journal_entries),
        key=lambda x: x.timestamp if hasattr(x, 'timestamp') else x.created_at,
        reverse=True
    )[:6]

    return render(request, 'dashboard/dashboard.html', {
        'mood_emojis': mood_emojis,
        'mood_message': mood_message,
        'mood_data': mood_data,
        'mood_chart_labels': json.dumps(labels),
        'mood_chart_data': json.dumps(values),
        'streak': streak,
        'recent_activities': recent_activities,
    })

mood_emojis = {
    'very sad': '😢',
    'sad': '🙁',
    'neutral': '😐',
    'good': '🙂',
    'happy': '😁',
}

mood_messages = {
    'very_sad': "We're here for you. Take it easy today. 💙",
    'sad': "Thank you for sharing. Maybe try a breathing exercise. 🌬️",
    'neutral': "Balanced. Reflect on what might lift you up today. ⚖️",
    'good': "Nice! Keep this energy going. 🚀",
    'happy': "Fantastic! Remember this feeling and what contributed to it in your journal. 🎉",
}

@csrf_exempt  # only for development; better to use CSRF token in production
def log_mood(request):
    if request.method == 'POST':
        mood = request.POST.get('mood')
        if mood:
            MoodEntry.objects.create(user=request.user, mood=mood, timestamp=datetime.now())
            request.session['mood_message'] = mood_messages.get(mood, "Mood logged.")
        return redirect('dashboard')

def mood_to_numeric(mood):
    mood_scale = {
        'very sad': 1,
        'sad': 2,
        'neutral': 3,
        'good': 4,
        'happy': 5,
    }
    return mood_scale.get(mood, 3)

@login_required
def mood_data(request):
    try:
        moods = list(
            MoodEntry.objects.filter(user=request.user)
            .order_by('timestamp')
            .values('timestamp', 'mood')
        )

        # Map moods to numerical values for charting
        mood_map = {
            'very sad': 1,
            'sad': 2,
            'neutral': 3,
            'good': 4,
            'happy': 5,
        }

        chart_data = {
            'labels': [m['timestamp'].strftime("%d %b") for m in moods],
            'values': [mood_map[m['mood']] for m in moods]
        }

        logger.debug("Chart Data: %s", chart_data)
        return JsonResponse(chart_data)
    except Exception as e:
        logger.error("Error generating mood data: %s", e)
        return JsonResponse({'error': 'Failed to generate mood data'}, status=500)

def calculate_streak(user):
    today = localdate()
    entries = MoodEntry.objects.filter(user=user).order_by('-timestamp')
    streak = 0
    day_check = today

    for entry in entries:
        entry_date = entry.timestamp.date()
        if entry_date == day_check:
            streak += 1
            day_check -= timedelta(days=1)
        elif entry_date < day_check:
            break  # Streak ended
    return streak

@login_required
def mood_history(request):
    moods = MoodEntry.objects.filter(user=request.user).order_by('timestamp')
    mood_data = {
        "labels": [mood.timestamp.strftime("%Y-%m-%d") for mood in moods],
        "values": [mood.mood for mood in moods],
    }
    return JsonResponse(mood_data)


