from django import forms
from .models import ContactSubmission

class ContactForm(forms.ModelForm):
    # Honeypot field: legitimate visitors leave this empty.
    website = forms.CharField(required=False, widget=forms.HiddenInput)
    class Meta:
        model = ContactSubmission
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your email address'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'placeholder': 'Write your message...', 'rows': 5}),
        }
    def clean_website(self):
        value = self.cleaned_data.get('website')
        if value: raise forms.ValidationError('Invalid submission.')
        return value
