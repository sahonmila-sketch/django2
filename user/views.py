from django.shortcuts import render
from django.http import HttpResponse

def pro(request):
    return HttpResponse("django 1")

def pro2(request):
    return HttpResponse("django 2")

def pro3(request):
    return HttpResponse("django 3")

# Create your views here.
