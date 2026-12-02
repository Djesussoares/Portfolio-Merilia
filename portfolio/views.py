
from django.shortcuts import render, redirect
from .models import (
    Profile, Education, Skill,
    Project, Experience, ContactMessage
)

def home(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            naran=request.POST.get('naran'),
            email=request.POST.get('email'),
            assuntu=request.POST.get('assuntu'),
            mensajen=request.POST.get('mensajen')
        )
        return redirect('/#contact')

    context = {
        'profile': Profile.objects.first(),
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
    }

    return render(request, 'portfolio/index.html', context)
