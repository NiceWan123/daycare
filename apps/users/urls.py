from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Admin URLs
    path('add-teacher/', views.add_teacher, name='add_teacher'),
    path('add-parent/', views.add_parent, name='add_parent'),
    path('add-child/', views.add_child, name='add_child'),
    
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('parents/', views.parent_list, name='parent_list'),
    path('children/', views.child_list, name='child_list'),
    
    path('enrollments/', views.enrollment_list, name='enrollment_list'),
    path('enrollment/<int:enrollment_id>/approve/', views.approve_enrollment, name='approve_enrollment'),
    path('enrollment/<int:enrollment_id>/reject/', views.reject_enrollment, name='reject_enrollment'),
]
