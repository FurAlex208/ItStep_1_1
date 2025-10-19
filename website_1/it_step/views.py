from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, "it_step/index.html")

def about(request):
    return render(request, "it_step/about.html")

def contact(request):
    return render(request, "it_step/contact.html")

def main_page(request):
    return render(request, "it_step/index.html")
