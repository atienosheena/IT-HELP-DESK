
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .forms import TicketForm, ResolveTicketForm, TicketFeedbackForm
from .models import Ticket, TicketFeedback
from accounts.models import UserProfile
from django.utils import timezone
from notifications.models import Notification
from django.contrib.auth import get_user_model
from django.db.models import Q


def notify_administrators(ticket, message):

    User = get_user_model()

    administrators = User.objects.filter(
        Q(is_staff=True) | Q(is_superuser=True)
    )

    for administrator in administrators:
        Notification.objects.create(
            recipient=administrator,
            ticket=ticket,
            message=message
        )


@login_required
def submit_ticket(request):

    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()

            approved_technicians = UserProfile.objects.filter(
                role='technician',
                is_approved=True
            ).select_related('user')

            for technician in approved_technicians:
                Notification.objects.create(
                    recipient=technician.user,
                    ticket=ticket,
                    message=f'New support ticket submitted: {ticket.title}'
                )
                notify_administrators(
    ticket,
    f'New ticket submitted by {request.user.username}: {ticket.title}'
)
            messages.success(
                request,
                'Your support ticket has been submitted successfully!'
            )
            
            return redirect('dashboard')

    else:
        form = TicketForm()

    return render(
        request,
        'tickets/submit_ticket.html',
        {'form': form}
    )


@login_required
def my_tickets(request):

    tickets = Ticket.objects.filter(
        created_by=request.user
    ).order_by('-created_at')

    return render(
        request,
        'tickets/my_tickets.html',
        {'tickets': tickets}
    )


@login_required
def ticket_detail(request, ticket_id):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.user.is_superuser or request.user.is_staff:
        tickets = Ticket.objects.all()

    elif profile.role == 'technician' and profile.is_approved:
        tickets = Ticket.objects.filter(
            assigned_to=request.user
        ) | Ticket.objects.filter(
            assigned_to__isnull=True,
            status='open'
        )

    else:
        tickets = Ticket.objects.filter(
            created_by=request.user
        )

    ticket = get_object_or_404(
        tickets,
        id=ticket_id
    )

    return render(
        request,
        'tickets/ticket_detail.html',
        {'ticket': ticket}
    )


@login_required
def available_tickets(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if profile.role != 'technician' or not profile.is_approved:
        return redirect('dashboard')

    tickets = Ticket.objects.filter(
        assigned_to__isnull=True,
        status='open'
    ).order_by('-created_at')

    return render(
        request,
        'tickets/available_tickets.html',
        {'tickets': tickets}
    )



@login_required
@require_POST
def claim_ticket(request, ticket_id):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if profile.role != 'technician' or not profile.is_approved:
        messages.error(
            request,
            'You are not authorized to claim tickets.'
        )
        return redirect('dashboard')

    from django.utils import timezone

    updated = Ticket.objects.filter(
        id=ticket_id,
        assigned_to__isnull=True,
        status='open'
    ).update(
        assigned_to=request.user,
        status='in_progress',
        updated_at=timezone.now()
    )

    if updated:

        ticket = Ticket.objects.get(id=ticket_id)

        Notification.objects.create(
            recipient=ticket.created_by,
            ticket=ticket,
            message=f'{request.user.username} has accepted your support ticket.'
        )

        messages.success(
            request,
            'Ticket successfully assigned to you!'
        )
        notify_administrators(
    ticket,
    f'Ticket "{ticket.title}" was accepted by technician {request.user.username}.'
)

    else:

        messages.error(
            request,
            'This ticket is no longer available. Another technician may have claimed it.'
        )

    return redirect('available_tickets')


@login_required
def assigned_tickets(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if profile.role != 'technician' or not profile.is_approved:
        return redirect('dashboard')

    tickets = Ticket.objects.filter(
        assigned_to=request.user
    ).order_by('-created_at')

    return render(
        request,
        'tickets/assigned_tickets.html',
        {'tickets': tickets}
    )
@login_required
@require_POST
def resolve_ticket(request, ticket_id):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if profile.role != 'technician' or not profile.is_approved:
        messages.error(
            request,
            'You are not authorized to resolve tickets.'
        )
        Notification.objects.create(
    recipient=ticket.created_by,
    ticket=ticket,
    message=f'Your support ticket "{ticket.title}" has been resolved by {request.user.username}.'
)
        notify_administrators(
    ticket,
    f'Ticket "{ticket.title}" was resolved by technician {request.user.username}.'
)
        return redirect('dashboard')

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id,
        assigned_to=request.user,
        status='in_progress'
    )

    form = ResolveTicketForm(request.POST, instance=ticket)

    if form.is_valid():
        ticket = form.save(commit=False)
        ticket.status = 'resolved'
        ticket.resolved_at = timezone.now()
        ticket.resolved_by = request.user
        ticket.save()

        messages.success(
            request,
            'Ticket successfully marked as resolved!'
        )

        return redirect('assigned_tickets')

    messages.error(
        request,
        'Please provide valid resolution notes.'
    )

    return redirect('assigned_tickets')
@login_required
def submit_feedback(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id,
        created_by=request.user,
        status='resolved'
    )

    # Prevent an employee from rating the same ticket twice.
    if TicketFeedback.objects.filter(ticket=ticket).exists():
        messages.info(
            request,
            'You have already submitted feedback for this ticket.'
        )
        return redirect('ticket_detail', ticket_id=ticket.id)

    if request.method == 'POST':
        form = TicketFeedbackForm(request.POST)

        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.ticket = ticket
            feedback.save()

            messages.success(
                request,
                'Thank you! Your feedback has been submitted successfully.'
            )

            return redirect('ticket_detail', ticket_id=ticket.id)

    else:
        form = TicketFeedbackForm()

    return render(
        request,
        'tickets/submit_feedback.html',
        {
            'form': form,
            'ticket': ticket
        }
    )