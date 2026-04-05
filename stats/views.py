from django.shortcuts import render
from stats.models import Stats

# Create your views here.

def statistics(request):
    stat = Stats.objects.all()
    
    context = {
        'stat':stat,
    }
    return render(request, 'statistics.html', context )