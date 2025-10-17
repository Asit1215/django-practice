from django.contrib import admin
from .import 
# Register your models here.

@admin.register(Student1)
class StudentAdmin(admin.ModelAdmin):
    list_display = {'name', 'age', 'city'}
    search_fields = {'name', 'city'}
    list_filter = {'age', 'city'}
    ordering = {'name'}