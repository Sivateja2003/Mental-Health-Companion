from django.db import models
from django.contrib.auth.models import User

class Session(models.Model):
    SESSION_TYPES = [
        ('breathing', 'Breathing'),
        ('meditation', 'Meditation'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='custom_sessions')
    session_type = models.CharField(max_length=20, choices=SESSION_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.session_type} on {self.timestamp.strftime('%Y-%m-%d %H:%M')}"
