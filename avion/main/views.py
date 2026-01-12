from django.shortcuts import render


def home(request):
    return render(request, 'main/index.html')

def catalog(request):
    return render(request, "main/catalog.html")

def shopping(request):
    return render(request, 'main/shopping.html')

def about(request):
    return render(request, 'main/about.html')