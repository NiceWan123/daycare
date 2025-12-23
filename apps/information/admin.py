from django.contrib import admin
from .models import Event, Announcement, BotMessage, ChatRoom, ChatMessage, ChatbotLog

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'event_date', 'start_time', 'end_time', 'is_active', 'created_by']
    list_filter = ['event_type', 'is_active', 'event_date']
    search_fields = ['title', 'description']
    date_hierarchy = 'event_date'

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'target_audience', 'is_active', 'created_at', 'expiry_date']
    list_filter = ['priority', 'target_audience', 'is_active', 'created_at']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'

@admin.register(BotMessage)
class BotMessageAdmin(admin.ModelAdmin):
    list_display = ['category', 'question', 'times_triggered', 'is_active', 'order']
    list_filter = ['category', 'is_active']
    search_fields = ['question', 'answer', 'keywords']
    ordering = ['category', 'order']

@admin.register(ChatRoom)
class ChatRoomAdmin(admin.ModelAdmin):
    list_display = ['parent', 'teacher', 'subject', 'is_active', 'is_closed', 'created_at', 'updated_at']
    list_filter = ['is_active', 'is_closed', 'created_at']
    search_fields = ['parent__user__username', 'teacher__user__username', 'subject']
    date_hierarchy = 'created_at'

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['chat_room', 'sender', 'message', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['message', 'sender__username']
    date_hierarchy = 'created_at'

@admin.register(ChatbotLog)
class ChatbotLogAdmin(admin.ModelAdmin):
    list_display = ['parent', 'question', 'was_helpful', 'timestamp']
    list_filter = ['was_helpful', 'timestamp']
    search_fields = ['question', 'answer', 'parent__user__username']
    date_hierarchy = 'timestamp'
