
import django.shortcuts
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from tickets.models import Ticket
from accounts.models import UserProfile


@login_required
def dashboard_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.user.is_superuser or request.user.is_staff or profile.role == 'admin':
        tickets = Ticket.objects.all()

    elif profile.role == 'technician':
        tickets = Ticket.objects.filter(
            assigned_to=request.user
        )

    else:
        tickets = Ticket.objects.filter(
            created_by=request.user
        )

    context = {
        'total_tickets': tickets.count(),
        'open_tickets': tickets.filter(status='open').count(),
        'in_progress': tickets.filter(status='in_progress').count(),
        'resolved_tickets': tickets.filter(status='resolved').count(),
        'recent_tickets': tickets.order_by('-created_at')[:5],
    }

    return django.shortcuts.render(request, 'dashboard/home.html', context)
@login_required
def technician_dashboard(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'technician' or not profile.is_approved:
        return django.shortcuts.redirect('dashboard')

    tickets = Ticket.objects.filter(
        assigned_to=request.user
    ).order_by('-created_at')

    context = {
        'total_tickets': tickets.count(),
        'open_tickets': tickets.filter(status='open').count(),
        'in_progress': tickets.filter(status='in_progress').count(),
        'resolved_tickets': tickets.filter(status='resolved').count(),
        'recent_tickets': tickets[:5],
    }

    return django.shortcuts.render(
        request,
        'dashboard/technician_dashboard.html',
        context
    )