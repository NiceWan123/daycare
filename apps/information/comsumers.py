import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import ChatRoom, ChatMessage

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.room_group_name = f'chat_{self.room_id}'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['message']
        user_id = data['user_id']
        
        chat_message = await self.save_message(self.room_id, user_id, message)
        
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'user_id': user_id,
                'username': chat_message['username'],
                'timestamp': chat_message['timestamp']
            }
        )
    
    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'message': event['message'],
            'user_id': event['user_id'],
            'username': event['username'],
            'timestamp': event['timestamp']
        }))
    
    @database_sync_to_async
    def save_message(self, room_id, user_id, message):
        from apps.users.models import User
        
        chat_room = ChatRoom.objects.get(id=room_id)
        user = User.objects.get(id=user_id)
        
        chat_message = ChatMessage.objects.create(
            chat_room=chat_room,
            sender=user,
            message=message
        )
        
        chat_room.save()
        
        return {
            'username': user.get_full_name(),
            'timestamp': chat_message.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
