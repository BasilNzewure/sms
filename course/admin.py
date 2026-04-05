from django.contrib import admin
from .models import Course

# Register your models here.

class CourseAdmin(admin.ModelAdmin):
    list_display = ('Course_Id', 'Course_Name', 'Title', 'Category', 'Mode', 'Courseware', 'Added_Date', 'Date_Modified', 'course_image')
    list_display_links = ('Course_Id', 'Course_Name', 'Title', 'Category', 'Mode', 'Courseware', 'Added_Date', 'Date_Modified')
    
    prepopulated_fields = {'Slug':('Course_Name',)}
    
    ordering = ('-Added_Date',)
    fieldsets = ()
    
admin.site.register(Course, CourseAdmin)

admin.site.site_title ='Bin Binary Technologies Student Manager'
admin.site.index_title = 'Admin Dashboard'
admin.site.site_header = 'Bin Binary Technologies Students Dashboard'
