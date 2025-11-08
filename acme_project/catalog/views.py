from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

catalog = chr(127846)

def catalog_detail(request, pk):
    return HttpResponse(f'<h1>{catalog}</h1>')

def catalog_list(request):
    return HttpResponse(f'<h1>{catalog}{catalog}{catalog}</h1>')
