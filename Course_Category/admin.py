from django.contrib import admin
from Course_Category.models import Course_Category

# Register your models here.

class Coure_CategoryAdmin(admin.ModelAdmin):
    list_display = ['Category_Name', 'Description', 'Cat_Image']
    list_display_links = ('Category_Name', 'Description')
    
    prepopulated_fields = {'Slug':('Category_Name',)}
    fieldsets = ()
    
admin.site.register(Course_Category, Coure_CategoryAdmin)
