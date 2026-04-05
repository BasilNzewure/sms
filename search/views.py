from django.shortcuts import render
from django.http import HttpResponse
from course.models import Course
from certifications.models import Certifications
from Course_Category.models import Course_Category
from django.db.models import Q


# Create your views here.

def search(request):
    if request.method == 'GET':
        query = request.GET.get('q')
        
        if query:
            # Search courses
            courses = Course.objects.filter(
                Q(Course_Name__icontains=query) |
                Q(Title__icontains=query) |
                Q(Category__Category_Name__icontains=query)
            )
            
            # Search certifications (use 'name' lowercase)
            certifications = Certifications.objects.filter(
                Q(name__icontains=query)
            )
            
            # Search categories
            categories = Course_Category.objects.filter(
                Q(Category_Name__icontains=query) |
                Q(Description__icontains=query)
            )
            
            context = {
                'query': query,
                'courses': courses,
                'certifications': certifications,
                'categories': categories,
            }
            return render(request, 'search/search_results.html', context)
    
    return render(request, 'search/search_results.html')
