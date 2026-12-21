
from django.contrib.auth import get_user_model

from accounts.models import UserProfile
from tickets.models import Ticket


def admin_dashboard_stats(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return {}

    User = get_user_model()

    return {
        'admin_total_users': User.objects.count(),

        'admin_total_technicians': UserProfile.objects.filter(
            role='technician'
        ).count(),

        'admin_pending_technicians': UserProfile.objects.filter(
            role='technician',
            is_approved=False
        ).count(),

        'admin_total_tickets': Ticket.objects.count(),

        'admin_open_tickets': Ticket.objects.filter(
            status='open'
        ).count(),

        'admin_in_progress': Ticket.objects.filter(
            status='in_progress'
        ).count(),

        'admin_resolved_tickets': Ticket.objects.filter(
            status='resolved'
        ).count(),

        'admin_recent_tickets': Ticket.objects.select_related(
            'created_by',
            'assigned_to'
        ).order_by('-created_at')[:5],
    }
