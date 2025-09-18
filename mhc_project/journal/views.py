from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import JournalEntry
from textblob import TextBlob


@login_required
def journal_entry(request):
    sentiment = None
    if request.method == "POST":
        content = request.POST.get("entry")
        blob = TextBlob(content)
        sentiment = blob.sentiment.polarity
        
        if sentiment > 0.1:
            feedback = "Your entry seems positive. Keep it up!"
        elif sentiment < -0.1:
            feedback = "Your entry seems a bit negative. Take care, maybe talk to the AI companion!"
        else:
            feedback = "Your mood seems neutral today."

        JournalEntry.objects.create(
            user=request.user,
            content=content,
            sentiment_score=sentiment,
            feedback=feedback
        )
        return render(request, "journal/entry_result.html", {
            "feedback": feedback,
            "score": sentiment
        })

    return render(request, "journal/journal_entry.html")


@login_required
def journal_history(request):
    entries = JournalEntry.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'journal/journal_history.html', {'entries': entries})

@login_required
def edit_entry(request, entry_id):
    entry = get_object_or_404(JournalEntry, id=entry_id, user=request.user)

    if request.method == 'POST':
        content = request.POST.get('entry')
        blob = TextBlob(content)
        sentiment = blob.sentiment.polarity

        if sentiment > 0.1:
            feedback = "Your entry seems positive. Keep it up!"
        elif sentiment < -0.1:
            feedback = "Your entry seems a bit negative. Take care, maybe talk to the AI companion!"
        else:
            feedback = "Your mood seems neutral today."

        entry.content = content
        entry.sentiment_score = sentiment
        entry.feedback = feedback
        entry.save()

        return redirect('journal_history')

    return render(request, 'journal/edit_entry.html', {'entry': entry})

@login_required
def delete_entry(request, entry_id):
    entry = get_object_or_404(JournalEntry, id=entry_id, user=request.user)
    if request.method == 'POST':
        entry.delete()
        return redirect('journal_history')
    return render(request, 'journal/delete_entry.html', {'entry': entry})
