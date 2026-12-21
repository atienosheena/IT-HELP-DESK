from django.urls import path
from . import views

urlpatterns = [
    path('submit/', views.submit_ticket, name='submit_ticket'),
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),
    path('available/', views.available_tickets, name='available_tickets'),
    path(
    '<int:ticket_id>/claim/',
    views.claim_ticket,
    name='claim_ticket'
),
path(
    'assigned/',
    views.assigned_tickets,
    name='assigned_tickets'
),
path(
    '<int:ticket_id>/resolve/',
    views.resolve_ticket,
    name='resolve_ticket'
),
path(
    '<int:ticket_id>/feedback/',
    views.submit_feedback,
    name='submit_feedback'
),
]