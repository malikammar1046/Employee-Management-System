from django import forms

class BurnoutPredictionForm(forms.Form):
    monthly_hours = forms.IntegerField(label="Monthly Working Hours")
    absent_days = forms.IntegerField(label="Absent Days")
    overtime_hours = forms.IntegerField(label="Overtime Hours")
    salary = forms.IntegerField(label="Salary (PKR)")
    late_days = forms.IntegerField(label="Late Days")
    performance_score = forms.IntegerField(min_value=1, max_value=5)
