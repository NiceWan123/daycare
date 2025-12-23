from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Teacher, Parent, Child, Enrollment

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'user_type', 'is_active']
    list_filter = ['user_type', 'is_active', 'is_staff']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('user_type', 'phone_number', 'address', 'profile_picture', 'date_of_birth')
        }),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Additional Info', {
            'fields': ('user_type', 'phone_number', 'address', 'date_of_birth')
        }),
    )

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_id', 'specialization', 'date_hired', 'is_active']
    list_filter = ['is_active', 'date_hired']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'employee_id']

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ['user', 'occupation', 'emergency_contact', 'relationship_to_child']
    search_fields = ['user__username', 'user__first_name', 'user__last_name']

@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'parent', 'date_of_birth', 'gender', 'assigned_teacher', 'is_active']
    list_filter = ['gender', 'is_active', 'enrollment_date', 'assigned_teacher']
    search_fields = ['first_name', 'last_name', 'parent__user__username']
    date_hierarchy = 'enrollment_date'

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['child', 'school_year', 'status', 'enrollment_date', 'approved_by']
    list_filter = ['status', 'school_year', 'enrollment_date']
    search_fields = ['child__first_name', 'child__last_name', 'school_year']
    date_hierarchy = 'enrollment_date'

# ============================================================================
# FILE: apps/users/forms.py
# ============================================================================
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import User, Teacher, Parent, Child, Enrollment

class UserLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )

class TeacherCreationForm(UserCreationForm):
    employee_id = forms.CharField(max_length=20, required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    specialization = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    date_hired = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        required=True
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 
                  'password2', 'phone_number', 'address', 'date_of_birth', 
                  'profile_picture']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class ParentCreationForm(UserCreationForm):
    occupation = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    emergency_contact = forms.CharField(max_length=15, required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 
                  'password2', 'phone_number', 'address', 'date_of_birth', 
                  'profile_picture']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class ChildCreationForm(forms.ModelForm):
    class Meta:
        model = Child
        fields = ['parent', 'first_name', 'last_name', 'middle_name', 
                  'date_of_birth', 'gender', 'address', 'medical_info', 
                  'profile_picture', 'assigned_teacher']
        widgets = {
            'parent': forms.Select(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'middle_name': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'medical_info': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'assigned_teacher': forms.Select(attrs={'class': 'form-control'}),
        }

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['child', 'school_year', 'notes']
        widgets = {
            'child': forms.Select(attrs={'class': 'form-control'}),
            'school_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 2024-2025'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
