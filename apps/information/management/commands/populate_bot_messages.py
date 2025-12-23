from django.core.management.base import BaseCommand
from apps.information.models import BotMessage

class Command(BaseCommand):
    help = 'Populate the database with chatbot FAQ messages'

    def handle(self, *args, **kwargs):
        bot_messages = [
            {
                'category': 'general',
                'question': 'What are your school hours?',
                'keywords': 'hours, time, open, close, schedule',
                'answer': 'Our school operates from Monday to Friday, 8:00 AM to 3:00 PM. Students should arrive between 7:30 AM and 8:00 AM.',
                'order': 1
            },
            {
                'category': 'enrollment',
                'question': 'How do I enroll my child?',
                'keywords': 'enroll, enrollment, register, admission',
                'answer': 'To enroll your child, please visit our school office or contact us. You\'ll need to provide: birth certificate, immunization records, previous school records (if applicable), and parent/guardian ID.',
                'order': 1
            },
            {
                'category': 'enrollment',
                'question': 'What is the age requirement?',
                'keywords': 'age, requirement, old, years',
                'answer': 'Children must be at least 5 years old by the start of the school year to enroll in kindergarten.',
                'order': 2
            },
            {
                'category': 'grades',
                'question': 'How are students graded?',
                'keywords': 'grade, grading, assessment, evaluation',
                'answer': 'Students are assessed using a competency-based system with ratings: B (Beginning), D (Developing), and C (Consistent). Assessments are done quarterly across various developmental areas.',
                'order': 1
            },
            {
                'category': 'attendance',
                'question': 'What is the attendance policy?',
                'keywords': 'attendance, absent, present, late',
                'answer': 'Regular attendance is crucial for your child\'s development. Please notify us in advance if your child will be absent. Excessive absences may affect their progress.',
                'order': 1
            },
            {
                'category': 'payment',
                'question': 'What are the tuition fees?',
                'keywords': 'fee, tuition, payment, cost, price',
                'answer': 'For detailed information about tuition fees and payment schedules, please contact our school office directly or check your enrollment documents.',
                'order': 1
            },
            {
                'category': 'contact',
                'question': 'How can I contact the school?',
                'keywords': 'contact, phone, email, reach, call',
                'answer': 'You can reach us at: Phone: (123) 456-7890, Email: info@kindergarten.edu, or visit us during office hours 8:00 AM - 4:00 PM.',
                'order': 1
            },
            {
                'category': 'schedule',
                'question': 'When are parent-teacher conferences?',
                'keywords': 'conference, meeting, parent, teacher',
                'answer': 'Parent-teacher conferences are scheduled quarterly. You will receive notifications through our system. You can also request a meeting with your child\'s teacher at any time.',
                'order': 1
            },
        ]
        
        created_count = 0
        for msg_data in bot_messages:
            _, created = BotMessage.objects.get_or_create(
                category=msg_data['category'],
                question=msg_data['question'],
                defaults={
                    'keywords': msg_data['keywords'],
                    'answer': msg_data['answer'],
                    'order': msg_data['order']
                }
            )
            if created:
                created_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} bot messages')
        )