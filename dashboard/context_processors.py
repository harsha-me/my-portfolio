from portfolio.models import ContactMessage, Project


def dashboard_context(request):
    """Add common context variables to all dashboard templates."""
    if request.user.is_authenticated and request.path.startswith('/dashboard/'):
        return {
            'unread_messages': ContactMessage.objects.filter(is_read=False).count(),
            'total_projects': Project.objects.count(),
        }
    return {}
