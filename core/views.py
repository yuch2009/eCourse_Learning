from django.shortcuts import render


def home_view(request):
    """首页视图"""
    return render(request, 'home.html')

