from django import forms

DURATION_CHOICES = [
    ('1', '1 Month - ₹500'),
    ('3', '3 Months - ₹1400'),
    ('6', '6 Months - ₹2500'),
    ('12', '1 Year - ₹4500'),
]

class ApprovalIDForm(forms.Form):
    approval_id = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g. DBP20262253',
        })
    )
    route_from = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter starting point',
        })
    )
    route_to = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter destination',
        })
    )
    duration = forms.ChoiceField(
        choices=DURATION_CHOICES,
        widget=forms.RadioSelect()
    )