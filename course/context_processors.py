from .models import Course

def course_processor(request):
    
    return {
        'course': Course.objects.all()
    }