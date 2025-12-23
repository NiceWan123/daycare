from django.db import models
from apps.users.models import User, Teacher, Parent

class Event(models.Model):
    EVENT_TYPE_CHOICES = (
        ('schedule', 'Scheduled/Recurring'),
        ('onetime', 'One-Time Event'),
    )
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    event_type = models.CharField(max_length=10, choices=EVENT_TYPE_CHOICES)
    event_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    location = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='events_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.title} - {self.event_date}"
    
    class Meta:
        ordering = ['-event_date', '-start_time']


class Announcement(models.Model):
    PRIORITY_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    )
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    target_audience = models.CharField(max_length=20, choices=(
        ('all', 'All Users'),
        ('parents', 'Parents Only'),
        ('teachers', 'Teachers Only'),
    ), default='all')
    image = models.ImageField(upload_to='announcements/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='announcements_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    expiry_date = models.DateField(null=True, blank=True, help_text="Optional expiry date")
    
    def __str__(self):
        return f"{self.title} - {self.get_priority_display()}"
    
    class Meta:
        ordering = ['-created_at']


class BotMessage(models.Model):
    CATEGORY_CHOICES = (
        ('general', 'General Information'),
        ('enrollment', 'Enrollment'),
        ('schedule', 'Schedule & Events'),
        ('grades', 'Grades & Progress'),
        ('attendance', 'Attendance'),
        ('payment', 'Payment & Fees'),
        ('contact', 'Contact Information'),
    )
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    question = models.TextField(help_text="The question or trigger phrase")
    keywords = models.CharField(max_length=500, help_text="Comma-separated keywords for matching", blank=True)
    answer = models.TextField(help_text="The bot's response")
    order = models.IntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    times_triggered = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.get_category_display()} - {self.question[:50]}"
    
    def increment_trigger(self):
        self.times_triggered += 1
        self.save(update_fields=['times_triggered'])
    
    class Meta:
        ordering = ['category', 'order']


class ChatRoom(models.Model):
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE, related_name='chat_rooms')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='chat_rooms')
    subject = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    is_closed = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Chat: {self.parent.user.get_full_name()} - {self.teacher.user.get_full_name()}"
    
    class Meta:
        ordering = ['-updated_at']
        unique_together = ['parent', 'teacher']


class ChatMessage(models.Model):
    chat_room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.sender.username}: {self.message[:30]}"
    
    class Meta:
        ordering = ['created_at']


class ChatbotLog(models.Model):
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE, related_name='chatbot_logs')
    question = models.TextField()
    answer = models.TextField()
    bot_message = models.ForeignKey(BotMessage, on_delete=models.SET_NULL, null=True, blank=True, related_name='logs')
    was_helpful = models.BooleanField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.parent.user.username} - {self.timestamp}"
    
    class Meta:
        ordering = ['-timestamp']