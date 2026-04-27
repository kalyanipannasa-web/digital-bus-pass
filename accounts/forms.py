from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class StudentRegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = [
            'username',
            'email',
            # removed user_type ✅
            'password1',
            'password2',
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.user_type = 'student'  # ✅ hardcoded correctly
        if commit:
            user.save()
        return user