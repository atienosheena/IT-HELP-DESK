from django import forms
from .models import Ticket, TicketFeedback


class TicketForm(forms.ModelForm):

    class Meta:
        model = Ticket

        fields = [
            'title',
            'category',
            'priority',
            'description',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter a short problem title'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the technical problem...',
                'rows': 5
            }),
        }


class ResolveTicketForm(forms.ModelForm):

    class Meta:
        model = Ticket

        fields = ['resolution_notes']

        widgets = {
            'resolution_notes': forms.Textarea(attrs={
                'placeholder': 'Explain how you resolved this issue...',
                'rows': 5
            }),
        }


class TicketFeedbackForm(forms.ModelForm):

    class Meta:
        model = TicketFeedback

        fields = ['rating', 'comment']

        widgets = {
            'rating': forms.Select(),

            'comment': forms.Textarea(attrs={
                'placeholder': 'Share your experience with the technician...',
                'rows': 4
            }),
        }