from .models import Certifications

def certification_processor(request):
    
    return {
        'cert': Certifications.objects.all()
    }