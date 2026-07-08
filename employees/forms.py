from django import forms
from .models import Employee, BurnoutAssessment

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            'name',
            'email',
            'phone',
            'department',
            'designation',
            'salary',
            'date_joined',
            'is_active'
        ]
        widgets = {
            'date_joined': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            existing_classes = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = (existing_classes + ' form-control').strip()



class BurnoutAssessmentForm(forms.ModelForm):
    class Meta:
        model = BurnoutAssessment
        exclude = ['burnout_label', 'created_at']
        
        
