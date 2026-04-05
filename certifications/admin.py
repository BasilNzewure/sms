from django.contrib import admin
from .models import Certifications

# Register your models here.

class CertificationsAdmin(admin.ModelAdmin):
    list_display = ['name', 'logo']
    list_display_links = ['name']
    
    fieldsets = ()
    
    
admin.site.register(Certifications, CertificationsAdmin)
