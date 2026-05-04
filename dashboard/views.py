from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta

from portfolio.models import (
    Profile, Skill, Project, Experience,
    Certification, Leadership, Interest, ContactMessage
)


# ── Authentication ──────────────────────────────────────────────

def dashboard_login(request):
    """Custom login page for the dashboard."""
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard:index')
        messages.error(request, 'Invalid credentials.')
    return render(request, 'dashboard/login.html')


def dashboard_logout(request):
    logout(request)
    return redirect('dashboard:login')


# ── Decorator ───────────────────────────────────────────────────

def login_required_dashboard(view_func):
    return login_required(view_func, login_url='dashboard:login')


# ── Dashboard Index ─────────────────────────────────────────────

@login_required_dashboard
def index(request):
    """Dashboard home with stats."""
    total_projects = Project.objects.count()
    total_skills = Skill.objects.filter(is_active=True).count()
    total_messages = ContactMessage.objects.count()
    unread_messages = ContactMessage.objects.filter(is_read=False).count()

    now = timezone.now()
    thirty_days_ago = now - timedelta(days=30)
    recent_messages = ContactMessage.objects.filter(created_at__gte=thirty_days_ago).count()

    messages_by_day = (
        ContactMessage.objects
        .filter(created_at__gte=now - timedelta(days=7))
        .extra({'date': "date(created_at)"})
        .values('date')
        .annotate(count=Count('id'))
        .order_by('date')
    )

    projects_by_status = (
        Project.objects.values('status').annotate(count=Count('id')).order_by('status')
    )

    skills_by_category = (
        Skill.objects.filter(is_active=True)
        .values('category')
        .annotate(count=Count('id'))
        .order_by('category')
    )

    recent_contacts = ContactMessage.objects.order_by('-created_at')[:5]
    recent_projects = Project.objects.order_by('-created_at')[:5]

    context = {
        'total_projects': total_projects,
        'total_skills': total_skills,
        'total_messages': total_messages,
        'unread_messages': unread_messages,
        'recent_messages_count': recent_messages,
        'messages_by_day': list(messages_by_day),
        'projects_by_status': list(projects_by_status),
        'skills_by_category': list(skills_by_category),
        'recent_contacts': recent_contacts,
        'recent_projects': recent_projects,
    }
    return render(request, 'dashboard/index.html', context)


# ── Profile ─────────────────────────────────────────────────────

@login_required_dashboard
def profile_manage(request):
    """Edit the site-wide profile."""
    profile = Profile.objects.first()
    if not profile:
        profile = Profile.objects.create()
    if request.method == 'POST':
        profile.full_name = request.POST.get('full_name', '')
        profile.tagline = request.POST.get('tagline', '')
        profile.bio = request.POST.get('bio', '')
        profile.email = request.POST.get('email', '')
        profile.phone = request.POST.get('phone', '')
        profile.location = request.POST.get('location', '')
        profile.github_url = request.POST.get('github_url', '')
        profile.linkedin_url = request.POST.get('linkedin_url', '')
        profile.twitter_url = request.POST.get('twitter_url', '')
        profile.dribbble_url = request.POST.get('dribbble_url', '')
        if request.FILES.get('avatar'):
            profile.avatar = request.FILES['avatar']
        if request.FILES.get('resume_file'):
            profile.resume_file = request.FILES['resume_file']
        profile.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('dashboard:profile')
    return render(request, 'dashboard/profile_form.html', {'profile': profile})


# ── Skills CRUD ─────────────────────────────────────────────────

@login_required_dashboard
def skill_list(request):
    skills = Skill.objects.all().order_by('category', 'order')
    return render(request, 'dashboard/skill_list.html', {'skills': skills})


@login_required_dashboard
def skill_create(request):
    if request.method == 'POST':
        Skill.objects.create(
            name=request.POST.get('name', ''),
            category=request.POST.get('category', 'languages'),
            icon=request.POST.get('icon', ''),
            order=int(request.POST.get('order', 0)),
            is_active=request.POST.get('is_active') == 'on',
        )
        messages.success(request, 'Skill created.')
        return redirect('dashboard:skill_list')
    return render(request, 'dashboard/skill_form.html', {'skill': None})


@login_required_dashboard
def skill_edit(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == 'POST':
        skill.name = request.POST.get('name', '')
        skill.category = request.POST.get('category', 'languages')
        skill.icon = request.POST.get('icon', '')
        skill.order = int(request.POST.get('order', 0))
        skill.is_active = request.POST.get('is_active') == 'on'
        skill.save()
        messages.success(request, 'Skill updated.')
        return redirect('dashboard:skill_list')
    return render(request, 'dashboard/skill_form.html', {'skill': skill})


@login_required_dashboard
def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    skill.delete()
    messages.success(request, 'Skill deleted.')
    return redirect('dashboard:skill_list')


# ── Education CRUD ──────────────────────────────────────────────

@login_required_dashboard
def education_list(request):
    education = Experience.objects.all().order_by('-start_year')
    return render(request, 'dashboard/education_list.html', {'education': education})


@login_required_dashboard
def education_create(request):
    if request.method == 'POST':
        Experience.objects.create(
            title=request.POST.get('title', ''),
            institution=request.POST.get('institution', ''),
            description=request.POST.get('description', ''),
            start_year=request.POST.get('start_year', ''),
            end_year=request.POST.get('end_year', ''),
            location=request.POST.get('location', ''),
            is_current=request.POST.get('is_current') == 'on',
            order=int(request.POST.get('order', 0)),
        )
        messages.success(request, 'Education entry created.')
        return redirect('dashboard:education_list')
    return render(request, 'dashboard/education_form.html', {'education': None})


@login_required_dashboard
def education_edit(request, pk):
    edu = get_object_or_404(Experience, pk=pk)
    if request.method == 'POST':
        edu.title = request.POST.get('title', '')
        edu.institution = request.POST.get('institution', '')
        edu.description = request.POST.get('description', '')
        edu.start_year = request.POST.get('start_year', '')
        edu.end_year = request.POST.get('end_year', '')
        edu.location = request.POST.get('location', '')
        edu.is_current = request.POST.get('is_current') == 'on'
        edu.order = int(request.POST.get('order', 0))
        edu.save()
        messages.success(request, 'Education entry updated.')
        return redirect('dashboard:education_list')
    return render(request, 'dashboard/education_form.html', {'education': edu})


@login_required_dashboard
def education_delete(request, pk):
    edu = get_object_or_404(Experience, pk=pk)
    edu.delete()
    messages.success(request, 'Education entry deleted.')
    return redirect('dashboard:education_list')


# ── Projects CRUD ───────────────────────────────────────────────

@login_required_dashboard
def project_list(request):
    projects = Project.objects.all().order_by('order', '-created_at')
    return render(request, 'dashboard/project_list.html', {'projects': projects})


@login_required_dashboard
def project_create(request):
    if request.method == 'POST':
        project = Project(
            title=request.POST.get('title', ''),
            slug=request.POST.get('slug', ''),
            description=request.POST.get('description', ''),
            short_description=request.POST.get('short_description', ''),
            technologies=request.POST.get('technologies', ''),
            github_url=request.POST.get('github_url', ''),
            live_url=request.POST.get('live_url', ''),
            status=request.POST.get('status', 'draft'),
            featured=request.POST.get('featured') == 'on',
            order=int(request.POST.get('order', 0)),
        )
        if request.FILES.get('image'):
            project.image = request.FILES['image']
        project.save()
        messages.success(request, 'Project created.')
        return redirect('dashboard:project_list')
    return render(request, 'dashboard/project_form.html', {'project': None})


@login_required_dashboard
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.title = request.POST.get('title', '')
        project.slug = request.POST.get('slug', '')
        project.description = request.POST.get('description', '')
        project.short_description = request.POST.get('short_description', '')
        project.technologies = request.POST.get('technologies', '')
        project.github_url = request.POST.get('github_url', '')
        project.live_url = request.POST.get('live_url', '')
        project.status = request.POST.get('status', 'draft')
        project.featured = request.POST.get('featured') == 'on'
        project.order = int(request.POST.get('order', 0))
        if request.FILES.get('image'):
            project.image = request.FILES['image']
        project.save()
        messages.success(request, 'Project updated.')
        return redirect('dashboard:project_list')
    return render(request, 'dashboard/project_form.html', {'project': project})


@login_required_dashboard
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    project.delete()
    messages.success(request, 'Project deleted.')
    return redirect('dashboard:project_list')


# ── Certifications CRUD ─────────────────────────────────────────

@login_required_dashboard
def certification_list(request):
    certs = Certification.objects.all().order_by('order')
    return render(request, 'dashboard/certification_list.html', {'certifications': certs})


@login_required_dashboard
def certification_create(request):
    if request.method == 'POST':
        Certification.objects.create(
            name=request.POST.get('name', ''),
            issuer=request.POST.get('issuer', ''),
            year=request.POST.get('year', ''),
            url=request.POST.get('url', ''),
            order=int(request.POST.get('order', 0)),
            is_active=request.POST.get('is_active') == 'on',
        )
        messages.success(request, 'Certification created.')
        return redirect('dashboard:certification_list')
    return render(request, 'dashboard/certification_form.html', {'certification': None})


@login_required_dashboard
def certification_edit(request, pk):
    cert = get_object_or_404(Certification, pk=pk)
    if request.method == 'POST':
        cert.name = request.POST.get('name', '')
        cert.issuer = request.POST.get('issuer', '')
        cert.year = request.POST.get('year', '')
        cert.url = request.POST.get('url', '')
        cert.order = int(request.POST.get('order', 0))
        cert.is_active = request.POST.get('is_active') == 'on'
        cert.save()
        messages.success(request, 'Certification updated.')
        return redirect('dashboard:certification_list')
    return render(request, 'dashboard/certification_form.html', {'certification': cert})


@login_required_dashboard
def certification_delete(request, pk):
    cert = get_object_or_404(Certification, pk=pk)
    cert.delete()
    messages.success(request, 'Certification deleted.')
    return redirect('dashboard:certification_list')


# ── Leadership CRUD ─────────────────────────────────────────────

@login_required_dashboard
def leadership_list(request):
    items = Leadership.objects.all().order_by('order')
    return render(request, 'dashboard/leadership_list.html', {'leadership': items})


@login_required_dashboard
def leadership_create(request):
    if request.method == 'POST':
        Leadership.objects.create(
            role=request.POST.get('role', ''),
            organization=request.POST.get('organization', ''),
            description=request.POST.get('description', ''),
            start_year=request.POST.get('start_year', ''),
            end_year=request.POST.get('end_year', ''),
            is_current=request.POST.get('is_current') == 'on',
            order=int(request.POST.get('order', 0)),
            is_active=request.POST.get('is_active') == 'on',
        )
        messages.success(request, 'Leadership entry created.')
        return redirect('dashboard:leadership_list')
    return render(request, 'dashboard/leadership_form.html', {'leadership': None})


@login_required_dashboard
def leadership_edit(request, pk):
    item = get_object_or_404(Leadership, pk=pk)
    if request.method == 'POST':
        item.role = request.POST.get('role', '')
        item.organization = request.POST.get('organization', '')
        item.description = request.POST.get('description', '')
        item.start_year = request.POST.get('start_year', '')
        item.end_year = request.POST.get('end_year', '')
        item.is_current = request.POST.get('is_current') == 'on'
        item.order = int(request.POST.get('order', 0))
        item.is_active = request.POST.get('is_active') == 'on'
        item.save()
        messages.success(request, 'Leadership entry updated.')
        return redirect('dashboard:leadership_list')
    return render(request, 'dashboard/leadership_form.html', {'leadership': item})


@login_required_dashboard
def leadership_delete(request, pk):
    item = get_object_or_404(Leadership, pk=pk)
    item.delete()
    messages.success(request, 'Leadership entry deleted.')
    return redirect('dashboard:leadership_list')


# ── Interests CRUD ──────────────────────────────────────────────

@login_required_dashboard
def interest_list(request):
    items = Interest.objects.all().order_by('order')
    return render(request, 'dashboard/interest_list.html', {'interests': items})


@login_required_dashboard
def interest_create(request):
    if request.method == 'POST':
        Interest.objects.create(
            name=request.POST.get('name', ''),
            icon=request.POST.get('icon', ''),
            description=request.POST.get('description', ''),
            order=int(request.POST.get('order', 0)),
            is_active=request.POST.get('is_active') == 'on',
        )
        messages.success(request, 'Interest created.')
        return redirect('dashboard:interest_list')
    return render(request, 'dashboard/interest_form.html', {'interest': None})


@login_required_dashboard
def interest_edit(request, pk):
    item = get_object_or_404(Interest, pk=pk)
    if request.method == 'POST':
        item.name = request.POST.get('name', '')
        item.icon = request.POST.get('icon', '')
        item.description = request.POST.get('description', '')
        item.order = int(request.POST.get('order', 0))
        item.is_active = request.POST.get('is_active') == 'on'
        item.save()
        messages.success(request, 'Interest updated.')
        return redirect('dashboard:interest_list')
    return render(request, 'dashboard/interest_form.html', {'interest': item})


@login_required_dashboard
def interest_delete(request, pk):
    item = get_object_or_404(Interest, pk=pk)
    item.delete()
    messages.success(request, 'Interest deleted.')
    return redirect('dashboard:interest_list')


# ── Contact Messages ────────────────────────────────────────────

@login_required_dashboard
def message_list(request):
    messages_qs = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'dashboard/message_list.html', {'messages': messages_qs})


@login_required_dashboard
def message_detail(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    if not msg.is_read:
        msg.is_read = True
        msg.save()
    return render(request, 'dashboard/message_detail.html', {'message': msg})


@login_required_dashboard
def message_delete(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    msg.delete()
    messages.success(request, 'Message deleted.')
    return redirect('dashboard:message_list')
