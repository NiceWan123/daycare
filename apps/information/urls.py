from django.urls import path
from . import views

app_name = 'information'

urlpatterns = [
    path('announcements/', views.announcements_view, name='announcements'),
    path('events/', views.events_view, name='events'),
    path('chatbot/query/', views.chatbot_query, name='chatbot_query'),
    path('chatbot/request-teacher/', views.request_teacher_chat, name='request_teacher_chat'),
    path('chat/<int:room_id>/', views.chat_room_view, name='chat_room'),
    path('teacher/chats/', views.teacher_chats, name='teacher_chats'),
]
