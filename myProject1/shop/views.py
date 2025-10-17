from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("<h1>Shop Home page</h1>")

def products(request):
    return HttpResponse("<h1>Shop products page</h1>")