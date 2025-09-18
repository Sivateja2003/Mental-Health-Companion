from django.shortcuts import render
from .models import UserAchievement, Streak

def achievements_view(request):
    achievements = UserAchievement.objects.filter(user=request.user)
    streak = Streak.objects.filter(user=request.user).first()
    return render(request, 'gamification/achievements.html', {
        'achievements': achievements,
        'streak': streak,
    })
