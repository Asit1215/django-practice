from django.contrib import admin
from portfolio.models import Student
from portfolio.models import Profile
from portfolio.models import HighlightName
# Register your models here.
admin.site.register(Student)
admin.site.register(Profile)
admin.site.register(HighlightName)