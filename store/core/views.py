from django.shortcuts import render

def home(request):
    return render(request, 'core/index.html')

from django.shortcuts import render

def index_view(request):
    return render(request, 'store/index.html')
