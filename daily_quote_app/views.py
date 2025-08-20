from django.shortcuts import render
import random

def home(request):
    # List of motivational quotes with authors
    quotes_list = [
        {"quote": "The best way to get started is to quit talking and begin doing.", "author": "Walt Disney"},
        {"quote": "Don't let yesterday take up too much of today.", "author": "Will Rogers"},
        {"quote": "It's not whether you get knocked down, it's whether you get up.", "author": "Vince Lombardi"},
        {"quote": "People who are crazy enough to think they can change the world, are the ones who do.", "author": "Steve Jobs"},
        {"quote": "Failure will never overtake me if my determination to succeed is strong enough.", "author": "Og Mandino"}
    ]

    # Pick a random quote
    selected = random.choice(quotes_list)

    context = {
        "quote": selected["quote"],
        "author": selected["author"]
    }

    return render(request, 'daily_quote_app/home.html', context)

def about(request):
    return render(request, 'daily_quote_app/about.html')

def contact(request):
    return render(request, 'daily_quote_app/contact.html')
