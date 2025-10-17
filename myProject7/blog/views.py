from django.shortcuts import render
from datetime import datetime
# Create your views here.

def blog_details(request):
    blogs = [
        {"title":"Django Basics", "is_featured":True, "author": "Asit Mandi"},
        {"title":"Django Advance", "is_featured": False, "author": ""},
        {"title":"Django REST Framwork", "is_featured": False, "author": "Rahul Kumar"},
    ]
    context = {
        "blog":blogs,
        "today":datetime.now(),
        "html_code":"<h1>Welcome to my Blog</h1>",
    }
    return render(request, 'blog/blog_list.html', context)
