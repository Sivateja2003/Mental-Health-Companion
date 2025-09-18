from django.contrib import admin
from .models import Badge, UserAchievement, Streak

admin.site.register(Badge)
admin.site.register(UserAchievement)
admin.site.register(Streak)
