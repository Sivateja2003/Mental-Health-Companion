from django.shortcuts import render
from .models import Resource, CrisisHelpline

def resources_home(request):
    resources = Resource.objects.all()
    return render(request, 'resources/resources_home.html', {'resources': resources})

def crisis_help(request):
    helplines = CrisisHelpline.objects.all()
    return render(request, 'resources/crisis_help.html', {'helplines': helplines})
