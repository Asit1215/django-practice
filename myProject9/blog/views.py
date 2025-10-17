from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'base.html')

def blog(request):
    students_list = [
        {"name":"Asit", "class":"12th"},
        {"name":"Kunal", "class":"10th"},
        {"name":"Manog", "class":"12th"},
        {"name":"Asit", "class":"12th"},
    ]
    return render(request, 'blog.html', {'student':students_list })