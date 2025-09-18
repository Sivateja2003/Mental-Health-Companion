import os
import openai
import logging
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.conf import settings

# Configure logging
logger = logging.getLogger(__name__)

openai.api_key = settings.OPENAI_API_KEY

@login_required
def chat_view(request):
    response_text = None
    user_input = None

    if request.method == "POST":
        user_input = request.POST.get("message")

        try:
            # Updated OpenAI API call
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a friendly mental health companion offering supportive and non-judgmental advice."},
                    {"role": "user", "content": user_input}
                ]
            )
            response_text = response['choices'][0]['message']['content'].strip()

        except Exception as e:
            # Log the exception details
            logger.error(f"Error with OpenAI API: {e}")
            response_text = "Sorry, I'm having trouble responding right now."

    return render(request, "ai_chat/chat.html", {
        "response": response_text,
        "user_input": user_input
    })