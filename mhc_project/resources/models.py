from django.db import models

class Resource(models.Model):
    CATEGORY_CHOICES = [
        ('stress', 'Stress'),
        ('anxiety', 'Anxiety'),
        ('depression', 'Depression'),
        ('sleep', 'Sleep'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    link = models.URLField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    is_video = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class CrisisHelpline(models.Model):
    country = models.CharField(max_length=100)
    number = models.CharField(max_length=20)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.country} - {self.number}"
