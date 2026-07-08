from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import ShortURL
import random
import string

# Create your views here.
def genChars():
    key = string.ascii_letters + string.digits
    return "".join(random.choice(key) for _ in range(5))

def displayHome(request):
    shortened_url = None

    if request.method == 'POST':
        original_url = request.POST.get("original_link")
        existing = ShortURL.objects.filter(original_url=original_url).first()
        if existing:
             shortened_url = existing.shortened_url
        else:
            shortened_url = genChars()
            while ShortURL.objects.filter(shortened_url=shortened_url).exists():
                shortened_url = genChars()
            ShortURL.objects.create(
                original_url = original_url,
                shortened_url = shortened_url 
            )


    return render(request, 'home.html', { "shortened_url": shortened_url})

def redirect_url(request, shortened_url):
    link = get_object_or_404(ShortURL, shortened_url=shortened_url)
    return redirect(link.original_url)