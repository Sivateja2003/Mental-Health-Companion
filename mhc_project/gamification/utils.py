from datetime import date, timedelta
from .models import Streak, UserAchievement, Badge

def update_streak(user):
    today = date.today()
    streak, created = Streak.objects.get_or_create(user=user)
    
    if streak.last_activity == today:
        return  # already logged today

    if streak.last_activity == today - timedelta(days=1):
        streak.current_streak += 1
    else:
        streak.current_streak = 1

    streak.last_activity = today
    streak.save()

def award_badge(user, badge_name):
    badge = Badge.objects.get(name=badge_name)
    if not UserAchievement.objects.filter(user=user, badge=badge).exists():
        UserAchievement.objects.create(user=user, badge=badge)
