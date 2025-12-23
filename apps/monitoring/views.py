from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q, Count
from datetime import date, timedelta
from .models import Competency, Grade, Attendance, ProgressReport
from apps.users.models import Child, Teacher

def is_teacher(user):
    return user.is_authenticated and user.user_type == 'teacher'

def is_parent(user):
    return user.is_authenticated and user.user_type == 'parent'

@login_required
@user_passes_test(is_teacher)
def student_list(request):
    teacher = request.user.teacher_profile
    students = Child.objects.filter(assigned_teacher=teacher, is_active=True)
    return render(request, 'teacher/student_list.html', {
        'students': students
    })

@login_required
@user_passes_test(is_teacher)
def grading_view(request, child_id):
    child = get_object_or_404(Child, id=child_id)
    teacher = request.user.teacher_profile
    
    if child.assigned_teacher != teacher:
        messages.error(request, 'You do not have permission to grade this student.')
        return redirect('monitoring:student_list')
    
    competencies = Competency.objects.filter(is_active=True).order_by('category', 'order')
    
    if request.method == 'POST':
        quarter = request.POST.get('quarter')
        school_year = request.POST.get('school_year')
        
        for competency in competencies:
            rating = request.POST.get(f'rating_{competency.id}')
            remarks = request.POST.get(f'remarks_{competency.id}', '')
            
            if rating:
                Grade.objects.update_or_create(
                    child=child,
                    competency=competency,
                    school_year=school_year,
                    quarter=quarter,
                    defaults={
                        'rating': rating,
                        'teacher': teacher,
                        'remarks': remarks
                    }
                )
        
        messages.success(request, f'Grades for {child.get_full_name()} saved successfully!')
        return redirect('monitoring:student_list')
    
    current_quarter = 'Q1'
    current_year = '2024-2025'
    
    grades = Grade.objects.filter(
        child=child,
        school_year=current_year,
        quarter=current_quarter
    ).select_related('competency')
    
    grades_dict = {grade.competency.id: grade for grade in grades}
    
    grouped_competencies = {}
    for comp in competencies:
        if comp.category not in grouped_competencies:
            grouped_competencies[comp.category] = []
        grouped_competencies[comp.category].append({
            'competency': comp,
            'grade': grades_dict.get(comp.id)
        })
    
    return render(request, 'teacher/grading.html', {
        'child': child,
        'grouped_competencies': grouped_competencies,
        'quarters': Grade.QUARTER_CHOICES,
        'current_quarter': current_quarter,
        'current_year': current_year
    })

@login_required
@user_passes_test(is_teacher)
def attendance_view(request):
    teacher = request.user.teacher_profile
    students = Child.objects.filter(assigned_teacher=teacher, is_active=True)
    
    if request.method == 'POST':
        attendance_date = request.POST.get('attendance_date')
        
        for student in students:
            status = request.POST.get(f'status_{student.id}')
            time_in = request.POST.get(f'time_in_{student.id}')
            time_out = request.POST.get(f'time_out_{student.id}')
            notes = request.POST.get(f'notes_{student.id}', '')
            
            if status:
                Attendance.objects.update_or_create(
                    child=student,
                    date=attendance_date,
                    defaults={
                        'status': status,
                        'time_in': time_in if time_in else None,
                        'time_out': time_out if time_out else None,
                        'teacher': teacher,
                        'notes': notes
                    }
                )
        
        messages.success(request, 'Attendance recorded successfully!')
        return redirect('monitoring:attendance')
    
    today = date.today()
    attendance_records = Attendance.objects.filter(
        child__in=students,
        date=today
    )
    
    attendance_dict = {att.child.id: att for att in attendance_records}
    
    students_with_attendance = []
    for student in students:
        students_with_attendance.append({
            'student': student,
            'attendance': attendance_dict.get(student.id)
        })
    
    return render(request, 'teacher/attendance.html', {
        'students_with_attendance': students_with_attendance,
        'today': today,
        'status_choices': Attendance.STATUS_CHOICES
    })

@login_required
@user_passes_test(is_parent)
def child_progress(request, child_id):
    parent = request.user.parent_profile
    child = get_object_or_404(Child, id=child_id, parent=parent)
    
    current_year = '2024-2025'
    grades = Grade.objects.filter(
        child=child,
        school_year=current_year
    ).select_related('competency').order_by('quarter', 'competency__category', 'competency__order')
    
    grades_by_quarter = {}
    for grade in grades:
        if grade.quarter not in grades_by_quarter:
            grades_by_quarter[grade.quarter] = {}
        
        category = grade.competency.get_category_display()
        if category not in grades_by_quarter[grade.quarter]:
            grades_by_quarter[grade.quarter][category] = []
        
        grades_by_quarter[grade.quarter][category].append(grade)
    
    today = date.today()
    month_start = today.replace(day=1)
    
    attendance_summary = Attendance.objects.filter(
        child=child,
        date__gte=month_start
    ).values('status').annotate(count=Count('status'))
    
    attendance_dict = {item['status']: item['count'] for item in attendance_summary}
    
    return render(request, 'parent/child_progress.html', {
        'child': child,
        'grades_by_quarter': grades_by_quarter,
        'attendance_summary': attendance_dict,
        'quarters': Grade.QUARTER_CHOICES
    })

# ============================================================================
# FILE: apps/monitoring/urls.py
# ============================================================================
from django.urls import path
from . import views

app_name = 'monitoring'

urlpatterns = [
    # Teacher URLs
    path('students/', views.student_list, name='student_list'),
    path('grading/<int:child_id>/', views.grading_view, name='grading'),
    path('attendance/', views.attendance_view, name='attendance'),
    
    # Parent URLs
    path('progress/<int:child_id>/', views.child_progress, name='child_progress'),
]