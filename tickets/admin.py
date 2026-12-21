
from django.contrib import admin
from .models import Ticket, TicketFeedback


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'created_by',
        'assigned_to',
        'category',
        'priority',
        'status',
        'created_at',
        'updated_at',
    )

    list_filter = (
        'status',
        'category',
        'priority',
        'created_at',
    )

    search_fields = (
        'title',
        'description',
        'created_by__username',
        'created_by__first_name',
        'created_by__last_name',
        'assigned_to__username',
        'assigned_to__first_name',
        'assigned_to__last_name',
    )

    list_select_related = (
        'created_by',
        'assigned_to',
    )

    date_hierarchy = 'created_at'

    ordering = ('-created_at',)

    list_per_page = 25

    readonly_fields = (
        'created_at',
        'updated_at',
        'resolved_at',
    )

    fieldsets = (
        ('Ticket Information', {
            'fields': (
                'title',
                'description',
                'category',
                'priority',
                'status',
            )
        }),

        ('Assignment Information', {
            'fields': (
                'created_by',
                'assigned_to',
            )
        }),

        ('Resolution Information', {
            'fields': (
                'resolution_notes',
                'resolved_by',
                'resolved_at',
            )
        }),

        ('Timestamps', {
            'fields': (
                'created_at',
                'updated_at',
            )
        }),
    )


@admin.register(TicketFeedback)
class TicketFeedbackAdmin(admin.ModelAdmin):

    list_display = (
        'ticket',
        'employee_name',
        'technician_name',
        'rating_display',
        'created_at',
    )

    list_filter = (
        'rating',
        'created_at',
    )

    search_fields = (
        'ticket__title',
        'ticket__created_by__username',
        'ticket__assigned_to__username',
        'comment',
    )

    list_select_related = (
        'ticket',
        'ticket__created_by',
        'ticket__assigned_to',
    )

    date_hierarchy = 'created_at'

    ordering = ('-created_at',)

    list_per_page = 25

    readonly_fields = ('created_at',)

    @admin.display(description='Employee')
    def employee_name(self, obj):
        return obj.ticket.created_by.username

    @admin.display(description='Technician')
    def technician_name(self, obj):
        if obj.ticket.assigned_to:
            return obj.ticket.assigned_to.username
        return 'Not assigned'

    @admin.display(description='Rating')
    def rating_display(self, obj):
        return obj.get_rating_display()