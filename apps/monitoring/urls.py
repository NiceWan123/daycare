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