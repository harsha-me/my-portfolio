from django.shortcuts import render, redirect
from django.contrib import messages
from .models import (
    Profile, Skill, Project, Experience,
    Certification, Leadership, Interest, ContactMessage
)


def home(request):
    """Render the single-page portfolio homepage with all sections."""
    profile = Profile.objects.first()
    if not profile:
        profile = Profile.objects.create()

    context = {
        'profile': profile,
        'skills': Skill.objects.filter(is_active=True),
        'projects': Project.objects.filter(status='published'),
        'education': Experience.objects.all(),
        'certifications': Certification.objects.filter(is_active=True),
        'leadership': Leadership.objects.filter(is_active=True),
        'interests': Interest.objects.filter(is_active=True),
    }
    return render(request, 'portfolio/home.html', context)


def project_detail(request, slug):
    """Show detail page for a single project."""
    project = Project.objects.filter(slug=slug, status='published').first()
    if not project:
        messages.error(request, 'Project not found.')
        return redirect('home')
    return render(request, 'portfolio/project_detail.html', {'project': project})


def contact_form(request):
    """Handle contact form submissions."""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if not all([name, email, subject, message]):
            messages.error(request, 'Please fill in all fields.')
            return redirect('home')

        ContactMessage.objects.create(
            name=name, email=email, subject=subject, message=message
        )
        messages.success(request, 'Message sent successfully!')
        return redirect('home')

    return redirect('home')
