from django.shortcuts import render

def home(request):
    """Home page view"""
    return render(request, 'conference/home.html')

def registration(request):
    """Registration page view"""
    return render(request, 'conference/registration.html')

def abstract_submission(request):
    """Abstract submission page view"""
    return render(request, 'conference/abstract_submission.html')

def schedule(request):
    """Daily program schedule page view"""
    return render(request, 'conference/schedule.html')

def downloads(request):
    """Downloads page view"""
    return render(request, 'conference/downloads.html')

def photos(request):
    """Photo gallery page view"""
    return render(request, 'conference/photos.html')
