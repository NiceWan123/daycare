from django import forms
from .models import Grade, Attendance, ProgressReport

class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['child', 'competency', 'school_year', 'quarter', 'rating', 'remarks']
        widgets = {
            'child': forms.Select(attrs={'class': 'form-control'}),
            'competency': forms.Select(attrs={'class': 'form-control'}),
            'school_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 2024-2025'}),
            'quarter': forms.Select(attrs={'class': 'form-control'}),
            'rating': forms.Select(attrs={'class': 'form-control'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['child', 'date', 'status', 'time_in', 'time_out', 'notes']
        widgets = {
            'child': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'time_in': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'time_out': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class ProgressReportForm(forms.ModelForm):
    class Meta:
        model = ProgressReport
        fields = ['child', 'school_year', 'quarter', 'general_remarks', 'strengths', 
                  'areas_for_improvement', 'teacher_recommendations', 
                  'days_present', 'days_absent', 'days_late']
        widgets = {
            'child': forms.Select(attrs={'class': 'form-control'}),
            'school_year': forms.TextInput(attrs={'class': 'form-control'}),
            'quarter': forms.Select(attrs={'class': 'form-control'}),
            'general_remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'strengths': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'areas_for_improvement': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'teacher_recommendations': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'days_present': forms.NumberInput(attrs={'class': 'form-control'}),
            'days_absent': forms.NumberInput(attrs={'class': 'form-control'}),
            'days_late': forms.NumberInput(attrs={'class': 'form-control'}),
        }