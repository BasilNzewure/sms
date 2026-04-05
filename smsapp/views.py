# from django.http import HttpResponse
from django.shortcuts import render
from stats.models import Stats
from certifications.models import Certifications
# from course.models import Course

def home(request):
    # return HttpResponse('Hello John Doe')
    stat = Stats.objects.all()
    
    
    return render(request, 'home.html',{
        'stat':stat
    })

def certifications(request):
    cert = Certifications.objects.all()
    
    return render(request, 'home.html', {
        'cert':cert
    })


