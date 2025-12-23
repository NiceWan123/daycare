from django.db import models
from apps.users.models import Child, Teacher

class Competency(models.Model):
    CATEGORY_CHOICES = (
        ('health', 'Health, Well-being, and Motor Development'),
        ('socio', 'Socio-Emotional Development'),
        ('listening', 'Language - Listening and Viewing'),
        ('speaking', 'Language - Speaking'),
        ('reading', 'Language - Reading'),
        ('writing', 'Language - Writing'),
        ('math', 'Mathematics'),
        ('science', 'Understanding the Physical and Natural Environment'),
    )
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    order = models.IntegerField(default=0, help_text="Display order within category")
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.get_category_display()} - {self.description[:50]}"
    
    class Meta:
        ordering = ['category', 'order']
        verbose_name_plural = 'Competencies'


class Grade(models.Model):
    QUARTER_CHOICES = (
        ('Q1', 'First Quarter'),
        ('Q2', 'Second Quarter'),
        ('Q3', 'Third Quarter'),
        ('Q4', 'Fourth Quarter'),
    )
    
    RATING_CHOICES = (
        ('B', 'Beginning'),
        ('D', 'Developing'),
        ('C', 'Consistent'),
    )
    
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name='grades')
    competency = models.ForeignKey(Competency, on_delete=models.CASCADE, related_name='grades')
    school_year = models.CharField(max_length=9, help_text="e.g., 2024-2025")
    quarter = models.CharField(max_length=2, choices=QUARTER_CHOICES)
    rating = models.CharField(max_length=1, choices=RATING_CHOICES)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='grades_given')
    remarks = models.TextField(blank=True)
    date_recorded = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.child.get_full_name()} - {self.competency.category} - {self.quarter}: {self.rating}"
    
    class Meta:
        ordering = ['-school_year', 'quarter', 'child', 'competency__category', 'competency__order']
        unique_together = ['child', 'competency', 'school_year', 'quarter']


class Attendance(models.Model):
    STATUS_CHOICES = (
        ('P', 'Present'),
        ('A', 'Absent'),
        ('L', 'Late'),
        ('E', 'Excused'),
    )
    
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    status = models.CharField(max_length=1, choices=STATUS_CHOICES)
    time_in = models.TimeField(null=True, blank=True)
    time_out = models.TimeField(null=True, blank=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='attendance_records')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.child.get_full_name()} - {self.date} - {self.get_status_display()}"
    
    class Meta:
        ordering = ['-date', 'child']
        unique_together = ['child', 'date']
        verbose_name_plural = 'Attendance Records'


class ProgressReport(models.Model):
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name='progress_reports')
    school_year = models.CharField(max_length=9)
    quarter = models.CharField(max_length=2, choices=Grade.QUARTER_CHOICES)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    general_remarks = models.TextField()
    strengths = models.TextField(blank=True)
    areas_for_improvement = models.TextField(blank=True)
    teacher_recommendations = models.TextField(blank=True)
    days_present = models.IntegerField(default=0)
    days_absent = models.IntegerField(default=0)
    days_late = models.IntegerField(default=0)
    generated_date = models.DateTimeField(auto_now_add=True)
    is_finalized = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.child.get_full_name()} - {self.school_year} {self.quarter}"
    
    class Meta:
        ordering = ['-school_year', 'quarter', 'child']
        unique_together = ['child', 'school_year', 'quarter']

# ============================================================================
# FILE: apps/monitoring/admin.py
# ============================================================================
from django.contrib import admin
from .models import Competency, Grade, Attendance, ProgressReport

@admin.register(Competency)
class CompetencyAdmin(admin.ModelAdmin):
    list_display = ['category', 'description', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['description']
    ordering = ['category', 'order']

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['child', 'competency', 'school_year', 'quarter', 'rating', 'teacher', 'date_recorded']
    list_filter = ['school_year', 'quarter', 'rating', 'competency__category']
    search_fields = ['child__first_name', 'child__last_name']
    date_hierarchy = 'date_recorded'

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['child', 'date', 'status', 'time_in', 'time_out', 'teacher']
    list_filter = ['status', 'date', 'teacher']
    search_fields = ['child__first_name', 'child__last_name']
    date_hierarchy = 'date'

@admin.register(ProgressReport)
class ProgressReportAdmin(admin.ModelAdmin):
    list_display = ['child', 'school_year', 'quarter', 'teacher', 'is_finalized', 'generated_date']
    list_filter = ['school_year', 'quarter', 'is_finalized']
    search_fields = ['child__first_name', 'child__last_name']
    date_hierarchy = 'generated_date'