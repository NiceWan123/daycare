from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.db.models import Q
from .models import Event, Announcement, BotMessage, ChatRoom, ChatMessage, ChatbotLog
from apps.users.models import Parent, Teacher

def is_parent(user):
    return user.is_authenticated and user.user_type == 'parent'

def is_teacher(user):
    return user.is_authenticated and user.user_type == 'teacher'

@login_required
def announcements_view(request):
    user = request.user
    
    if user.user_type == 'parent':
        announcements = Announcement.objects.filter(
            Q(target_audience='all') | Q(target_audience='parents'),
            is_active=True
        ).order_by('-created_at')
    elif user.user_type == 'teacher':
        announcements = Announcement.objects.filter(
            Q(target_audience='all') | Q(target_audience='teachers'),
            is_active=True
        ).order_by('-created_at')
    else:
        announcements = Announcement.objects.filter(is_active=True).order_by('-created_at')
    
    return render(request, 'parent/announcements.html', {
        'announcements': announcements
    })

@login_required
def events_view(request):
    from datetime import date
    events = Event.objects.filter(
        is_active=True,
        event_date__gte=date.today()
    ).order_by('event_date', 'start_time')
    
    return render(request, 'parent/events.html', {
        'events': events
    })

@login_required
@user_passes_test(is_parent)
def chatbot_query(request):
    if request.method == 'POST':
        parent = request.user.parent_profile
        question = request.POST.get('question', '').strip().lower()
        
        if not question:
            return JsonResponse({'error': 'Question is required'}, status=400)
        
        bot_messages = BotMessage.objects.filter(is_active=True)
        matched_message = None
        
        for bot_msg in bot_messages:
            if question in bot_msg.question.lower():
                matched_message = bot_msg
                break
            
            if bot_msg.keywords:
                keywords = [kw.strip().lower() for kw in bot_msg.keywords.split(',')]
                if any(kw in question for kw in keywords):
                    matched_message = bot_msg
                    break
        
        if matched_message:
            matched_message.increment_trigger()
            answer = matched_message.answer
            
            ChatbotLog.objects.create(
                parent=parent,
                question=question,
                answer=answer,
                bot_message=matched_message
            )
            
            return JsonResponse({
                'answer': answer,
                'matched': True,
                'category': matched_message.get_category_display()
            })
        else:
            answer = "I'm sorry, I don't have an answer to that question. Would you like to speak with a teacher?"
            
            ChatbotLog.objects.create(
                parent=parent,
                question=question,
                answer=answer
            )
            
            return JsonResponse({
                'answer': answer,
                'matched': False,
                'suggest_teacher': True
            })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
@user_passes_test(is_parent)
def request_teacher_chat(request):
    if request.method == 'POST':
        parent = request.user.parent_profile
        teacher_id = request.POST.get('teacher_id')
        subject = request.POST.get('subject', '')
        
        if not teacher_id:
            return JsonResponse({'error': 'Teacher is required'}, status=400)
        
        teacher = get_object_or_404(Teacher, id=teacher_id)
        
        chat_room, created = ChatRoom.objects.get_or_create(
            parent=parent,
            teacher=teacher,
            defaults={'subject': subject}
        )
        
        return JsonResponse({
            'success': True,
            'chat_room_id': chat_room.id,
            'created': created
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def chat_room_view(request, room_id):
    chat_room = get_object_or_404(ChatRoom, id=room_id)
    user = request.user
    
    if user.user_type == 'parent':
        if chat_room.parent.user != user:
            return redirect('users:dashboard')
    elif user.user_type == 'teacher':
        if chat_room.teacher.user != user:
            return redirect('users:dashboard')
    else:
        return redirect('users:dashboard')
    
    messages = chat_room.messages.select_related('sender').all()
    chat_room.messages.filter(is_read=False).exclude(sender=user).update(is_read=True)
    
    return render(request, 'teacher/chat_room.html', {
        'chat_room': chat_room,
        'messages': messages
    })

@login_required
@user_passes_test(is_teacher)
def teacher_chats(request):
    teacher = request.user.teacher_profile
    chat_rooms = ChatRoom.objects.filter(
        teacher=teacher,
        is_active=True
    ).select_related('parent__user').order_by('-updated_at')
    
    return render(request, 'teacher/chat_list.html', {
        'chat_rooms': chat_rooms
    })