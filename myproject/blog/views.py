from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("<h1>Hii everyone this is my first request page. and this is my first django server and i will be sucessed</h1>")

def about(request):
    return HttpResponse("<h2>This is my another server</h2>")