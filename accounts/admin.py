
from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'user_email',
        'role',
        'is_approved',
        'phone',
        'department',
    )

    list_filter = (
        'role',
        'is_approved',
    )

    search_fields = (
        'user__username',
        'user__first_name',
        'user__last_name',
        'user__email',
        'phone',
        'department',
    )

    list_editable = ('is_approved',)

    list_select_related = ('user',)

    ordering = ('role', 'user__username')

    list_per_page = 25

    actions = [
        'approve_technicians',
        'remove_technician_approval',
    ]

    @admin.display(description='Email', ordering='user__email')
    def user_email(self, obj):
        return obj.user.email

    @admin.action(description='Approve selected technicians')
    def approve_technicians(self, request, queryset):
        updated = queryset.filter(
            role='technician'
        ).update(is_approved=True)

        self.message_user(
            request,
            f'{updated} technician account(s) approved successfully.'
        )

    @admin.action(description='Remove approval from selected technicians')
    def remove_technician_approval(self, request, queryset):
        updated = queryset.filter(
            role='technician'
        ).update(is_approved=False)

        self.message_user(
            request,
            f'Approval removed from {updated} technician account(s).'
        )
