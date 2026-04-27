from django import forms
from .models import (
    StudentProfile,
    GovernmentEmployeeProfile,
    NonGovernmentEmployeeProfile,
    CitizenProfile,
    PWDProfile
)

INPUT = {'class': 'form-control', 'style': 'margin-bottom:10px;'}
FILE = {'class': 'form-control', 'style': 'margin-bottom:10px;'}

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = [
            'full_name', 'phone_number', 'aadhaar_number',
            'gender', 'age', 'address', 'postal_code',
            'route_from', 'route_to', 'college_name',
            'branch', 'year_of_study', 'student_id',
            'profile_photo', 'study_certificate', 'ssc_certificate',
        ]
        widgets = {
            'full_name':         forms.TextInput(attrs=INPUT),
            'phone_number':      forms.TextInput(attrs=INPUT),
            'aadhaar_number':    forms.TextInput(attrs=INPUT),
            'gender':            forms.TextInput(attrs=INPUT),
            'age':               forms.NumberInput(attrs=INPUT),
            'address':           forms.Textarea(attrs={**INPUT, 'rows': 3}),
            'postal_code':       forms.TextInput(attrs=INPUT),
            'route_from':        forms.TextInput(attrs=INPUT),
            'route_to':          forms.TextInput(attrs=INPUT),
            'college_name':      forms.TextInput(attrs=INPUT),
            'branch':            forms.TextInput(attrs=INPUT),
            'year_of_study':     forms.NumberInput(attrs=INPUT),
            'student_id':        forms.TextInput(attrs=INPUT),
            'profile_photo':     forms.FileInput(attrs=FILE),
            'study_certificate': forms.FileInput(attrs=FILE),
            'ssc_certificate':   forms.FileInput(attrs=FILE),
        }

class GovernmentEmployeeForm(forms.ModelForm):
    class Meta:
        model = GovernmentEmployeeProfile
        exclude = ['user']
        widgets = {
            'full_name':       forms.TextInput(attrs=INPUT),
            'phone_number':    forms.TextInput(attrs=INPUT),
            'department_name': forms.TextInput(attrs=INPUT),
            'employee_id':     forms.TextInput(attrs=INPUT),
            'pf_number':       forms.TextInput(attrs=INPUT),
            'office_address':  forms.Textarea(attrs={**INPUT, 'rows': 3}),
            'profile_photo':   forms.FileInput(attrs=FILE),
            'id_card_upload':  forms.FileInput(attrs=FILE),
        }

class NonGovernmentEmployeeForm(forms.ModelForm):
    class Meta:
        model = NonGovernmentEmployeeProfile
        exclude = ['user']
        widgets = {
            'full_name':     forms.TextInput(attrs=INPUT),
            'phone_number':  forms.TextInput(attrs=INPUT),
            'company_name':  forms.TextInput(attrs=INPUT),
            'employee_id':   forms.TextInput(attrs=INPUT),
            'work_location': forms.TextInput(attrs=INPUT),
            'designation':   forms.TextInput(attrs=INPUT),
            'profile_photo': forms.FileInput(attrs=FILE),
            'salary_slip':   forms.FileInput(attrs=FILE),
        }

class CitizenForm(forms.ModelForm):
    class Meta:
        model = CitizenProfile
        exclude = ['user']
        widgets = {
            'full_name':         forms.TextInput(attrs=INPUT),
            'phone_number':      forms.TextInput(attrs=INPUT),
            'occupation':        forms.TextInput(attrs=INPUT),
            'monthly_income':    forms.NumberInput(attrs=INPUT),
            'purpose_of_travel': forms.TextInput(attrs=INPUT),
            'profile_photo':     forms.FileInput(attrs=FILE),
            'residence_proof':   forms.FileInput(attrs=FILE),
        }

class PWDForm(forms.ModelForm):
    class Meta:
        model = PWDProfile
        exclude = ['user']
        widgets = {
            'full_name':             forms.TextInput(attrs=INPUT),
            'phone_number':          forms.TextInput(attrs=INPUT),
            'disability_type':       forms.TextInput(attrs=INPUT),
            'disability_percentage': forms.NumberInput(attrs=INPUT),
            'profile_photo':         forms.FileInput(attrs=FILE),
            'medical_certificate':   forms.FileInput(attrs=FILE),
            'disability_id_card':    forms.FileInput(attrs=FILE),
        }