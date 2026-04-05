from django.shortcuts import render, get_object_or_404
from .models import Course

# Create your views here.

def display_course(request):
    course = Course.objects.all()
    return render(request, 'course/course.html', {
        'course':course
    })

def course_detail(request, pk):
    courses = get_object_or_404(Course, pk = pk)
    return render(request, 'course/course_detail.html', {
        'courses': courses
    })
