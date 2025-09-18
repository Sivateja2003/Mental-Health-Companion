from django.db import models
from django.contrib.auth.models import User

class MoodEntry(models.Model):
    MOOD_CHOICES = [
        ('very sad', '😭 Very Sad'),
        ('sad', '😔 Sad'),
        ('neutral', '😐 Neutral'),
        ('good', '🙂 Good'),
        ('happy', '😁 Happy'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mood = models.CharField(max_length=20, choices=MOOD_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.mood} - {self.timestamp.strftime('%Y-%m-%d')}"
