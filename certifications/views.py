from django.shortcuts import render
from .models import Certifications

# Create your views here.

def certifications(request):
    cert = Certifications.objects.all()
    
    return render(request, 'home.html',{
        'cert': cert
    })