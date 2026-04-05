from django.contrib import admin
from .models import Stats

# Register your models here.

class StatsAdmin(admin.ModelAdmin):
    list_display = ['years_in_existence', 'students_count', 'on_time_batch', 'certified_trainers', 'course_count']
    ordering = ('years_in_existence',)
    list_display_links = ['years_in_existence','students_count', 'certified_trainers']
    
    # readonly_fields = ['years_in_existence']
    
    
    
admin.site.register(Stats, StatsAdmin)