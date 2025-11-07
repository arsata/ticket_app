from django import forms
from .ticket3_model import Ticket

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['title', 'description', 'priority', 'status']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),}