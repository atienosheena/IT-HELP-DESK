
from django.contrib import admin
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'recipient',
        'ticket',
        'message_preview',
        'is_read',
        'created_at',
    )

    list_filter = (
        'is_read',
        'created_at',
    )

    search_fields = (
        'recipient__username',
        'recipient__first_name',
        'recipient__last_name',
        'message',
        'ticket__title',
    )

    list_select_related = (
        'recipient',
        'ticket',
    )

    date_hierarchy = 'created_at'

    ordering = ('-created_at',)

    list_per_page = 25

    readonly_fields = ('created_at',)

    actions = [
        'mark_as_read',
        'mark_as_unread',
    ]

    @admin.display(description='Message')
    def message_preview(self, obj):
        if len(obj.message) > 70:
            return obj.message[:70] + '...'
        return obj.message

    @admin.action(description='Mark selected notifications as read')
    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)

        self.message_user(
            request,
            f'{updated} notification(s) marked as read.'
        )

    @admin.action(description='Mark selected notifications as unread')
    def mark_as_unread(self, request, queryset):
        updated = queryset.update(is_read=False)

        self.message_user(
            request,
            f'{updated} notification(s) marked as unread.'
        )
