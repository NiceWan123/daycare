from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
from .models import User, Teacher, Parent, Child, Enrollment
from .forms import (
    UserLoginForm, TeacherCreationForm, ParentCreationForm, 
    ChildCreationForm, EnrollmentForm
)

def is_admin(user):
    return user.is_authenticated and (user.is_superuser or user.user_type == 'admin')

def is_teacher(user):
    return user.is_authenticated and user.user_type == 'teacher'

def is_parent(user):
    return user.is_authenticated and user.user_type == 'parent'

def user_login(request):
    if request.user.is_authenticated:
        return redirect('users:dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_full_name()}!')
            return redirect('users:dashboard')
    else:
        form = UserLoginForm()
    
    return render(request, 'login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')

@login_required
def dashboard(request):
    user = request.user
    context = {'user': user}
    
    if user.is_superuser or user.user_type == 'admin':
        context['total_teachers'] = Teacher.objects.filter(is_active=True).count()
        context['total_parents'] = Parent.objects.count()
        context['total_children'] = Child.objects.filter(is_active=True).count()
        context['pending_enrollments'] = Enrollment.objects.filter(status='pending').count()
        return render(request, 'admin_dashboard/dashboard.html', context)
    
    elif user.user_type == 'teacher':
        teacher = user.teacher_profile
        context['students'] = Child.objects.filter(assigned_teacher=teacher, is_active=True)
        context['total_students'] = context['students'].count()
        return render(request, 'teacher/dashboard.html', context)
    
    elif user.user_type == 'parent':
        parent = user.parent_profile
        context['children'] = parent.children.filter(is_active=True)
        return render(request, 'parent/dashboard.html', context)
    
    return render(request, 'home.html', context)

@login_required
@user_passes_test(is_admin)
def add_teacher(request):
    if request.method == 'POST':
        form = TeacherCreationForm(request.POST, request.FILES)
        if form.is_valid():
            with transaction.atomic():
                user = form.save(commit=False)
                user.user_type = 'teacher'
                user.save()
                
                Teacher.objects.create(
                    user=user,
                    employee_id=form.cleaned_data['employee_id'],
                    specialization=form.cleaned_data.get('specialization', ''),
                    date_hired=form.cleaned_data['date_hired']
                )
                
            messages.success(request, f'Teacher {user.get_full_name()} added successfully!')
            return redirect('users:teacher_list')
    else:
        form = TeacherCreationForm()
    
    return render(request, 'admin_dashboard/add_user.html', {
        'form': form, 
        'user_type': 'Teacher'
    })

@login_required
@user_passes_test(is_admin)
def add_parent(request):
    if request.method == 'POST':
        form = ParentCreationForm(request.POST, request.FILES)
        if form.is_valid():
            with transaction.atomic():
                user = form.save(commit=False)
                user.user_type = 'parent'
                user.save()
                
                Parent.objects.create(
                    user=user,
                    occupation=form.cleaned_data.get('occupation', ''),
                    emergency_contact=form.cleaned_data['emergency_contact']
                )
                
            messages.success(request, f'Parent {user.get_full_name()} added successfully!')
            return redirect('users:parent_list')
    else:
        form = ParentCreationForm()
    
    return render(request, 'admin_dashboard/add_user.html', {
        'form': form,
        'user_type': 'Parent'
    })

@login_required
@user_passes_test(is_admin)
def add_child(request):
    if request.method == 'POST':
        form = ChildCreationForm(request.POST, request.FILES)
        if form.is_valid():
            child = form.save()
            messages.success(request, f'Child {child.get_full_name()} added successfully!')
            return redirect('users:child_list')
    else:
        form = ChildCreationForm()
    
    return render(request, 'admin_dashboard/add_user.html', {
        'form': form,
        'user_type': 'Child'
    })

@login_required
@user_passes_test(is_admin)
def enrollment_list(request):
    enrollments = Enrollment.objects.select_related('child', 'child__parent__user').all()
    return render(request, 'admin_dashboard/enrollment.html', {
        'enrollments': enrollments
    })

@login_required
@user_passes_test(is_admin)
def approve_enrollment(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    enrollment.status = 'approved'
    enrollment.approved_by = request.user
    enrollment.approved_date = timezone.now()
    enrollment.save()
    messages.success(request, f'Enrollment for {enrollment.child.get_full_name()} approved!')
    return redirect('users:enrollment_list')

@login_required
@user_passes_test(is_admin)
def reject_enrollment(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    enrollment.status = 'rejected'
    enrollment.save()
    messages.warning(request, f'Enrollment for {enrollment.child.get_full_name()} rejected.')
    return redirect('users:enrollment_list')

@login_required
@user_passes_test(is_admin)
def teacher_list(request):
    teachers = Teacher.objects.select_related('user').filter(is_active=True)
    return render(request, 'admin_dashboard/user_list.html', {
        'users': teachers,
        'user_type': 'Teachers'
    })

@login_required
@user_passes_test(is_admin)
def parent_list(request):
    parents = Parent.objects.select_related('user').all()
    return render(request, 'admin_dashboard/user_list.html', {
        'users': parents,
        'user_type': 'Parents'
    })

@login_required
@user_passes_test(is_admin)
def child_list(request):
    children = Child.objects.select_related('parent__user', 'assigned_teacher__user').filter(is_active=True)
    return render(request, 'admin_dashboard/user_list.html', {
        'users': children,
        'user_type': 'Children'
    })