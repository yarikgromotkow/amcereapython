from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def description(request):
    return HttpResponse('<h1>description Урра, описание компании работает!</h1>')
