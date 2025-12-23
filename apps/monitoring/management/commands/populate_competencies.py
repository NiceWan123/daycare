from django.core.management.base import BaseCommand
from apps.monitoring.models import Competency

class Command(BaseCommand):
    help = 'Populate the database with kindergarten competencies'

    def handle(self, *args, **kwargs):
        competencies = [
            # HEALTH, WELL-BEING, AND MOTOR DEVELOPMENT
            ('health', 'Demonstrates health habits that keep one clean and sanitary', 1),
            ('health', 'Demonstrates behaviors that promote personal safety', 2),
            ('health', 'Demonstrates locomotor skills such as walking, running, skipping, jumping, climbing correctly during play, dance or exercise activities', 3),
            ('health', 'Demonstrates non-locomotor skills such as pushing, pulling, turning, swaying, bending, throwing, catching, and kicking correctly during play, dance or exercise activities', 4),
            ('health', 'Demonstrates fine motor skills needed for self-care / self-help such as tooth brushing, buttoning, screwing and unscrewing lids, using spoon and fork correctly, etc.', 5),
            ('health', 'Demonstrates fine motor skills needed for creative self-expression/ art activities, such as tearing, cutting, pasting, copying, drawing, coloring, molding, painting, lacing, etc.', 6),
            ('health', 'Traces, copies, or writes letters and numerals', 7),
            
            # SOCIO-EMOTIONAL DEVELOPMENT
            ('socio', 'States personal information (name, gender, age, birthday)', 1),
            ('socio', 'Expresses personal interests and needs', 2),
            ('socio', 'Demonstrates readiness in trying out new experiences, and self-confidence in doing tasks independently', 3),
            ('socio', 'Expresses feelings in appropriate ways and in different situations', 4),
            ('socio', 'Follows school rules willingly and executes school tasks and routines well', 5),
            ('socio', 'Recognizes different emotions, acknowledges the feelings of others, and shows willingness to help', 6),
            ('socio', 'Shows respect in dealing with peers and adults', 7),
            ('socio', 'Identifies members of one\'s family', 8),
            ('socio', 'Identifies people and places in the school and community', 9),
            
            # LANGUAGE - Listening and Viewing
            ('listening', 'Distinguishes between elements of sounds e.g. pitch (low and high), volume (loud and soft)', 1),
            ('listening', 'Listens attentively to stories/poems/songs', 2),
            ('listening', 'Recalls details from stories/poems/songs listened to', 3),
            ('listening', 'Relate story events to personal experiences', 4),
            ('listening', 'Sequence events from a story listened to', 5),
            ('listening', 'Infer character traits and feelings', 6),
            ('listening', 'Identify simple cause-and-effect and problem-solution relationship of events in a story listened to or in a familiar situation', 7),
            ('listening', 'Predict story outcomes', 8),
            ('listening', 'Discriminates objects/pictures as same and different, identifies missing parts of objects/pictures, and identifies which objects do not belong to the group', 9),
            
            # LANGUAGE - Speaking
            ('speaking', 'Uses proper expressions in and polite greetings in appropriate situations', 1),
            ('speaking', 'Talks about details of objects, people, etc. using appropriate speaking vocabulary', 2),
            ('speaking', 'Participates actively in class activities (e.g., reciting poems, rhymes, etc.) and discussions by responding to questions accordingly', 3),
            ('speaking', 'Asks simple questions(who, what, where, when, why)', 4),
            ('speaking', 'Gives 1 to 2 step directions', 5),
            ('speaking', 'Retells simple stories or narrates personal experiences', 6),
            
            # LANGUAGE - Reading
            ('reading', 'Identifies sounds of letters (using the alphabet of the Mother Tongue)', 1),
            ('reading', 'Names uppercase and lower case letters (using the alphabet of the Mother Tongue)', 2),
            ('reading', 'Matches uppercase and lower case letters (using the alphabet of the Mother Tongue)', 3),
            ('reading', 'Identifies beginning sound of a given word', 4),
            ('reading', 'Distinguishes words that rhyme', 5),
            ('reading', 'Counts syllables in a given word', 6),
            ('reading', 'Identifies parts of the book (front and back, title, author, illustrator, etc.)', 7),
            ('reading', 'Shows interest in reading by browsing through books, predicting what the story is all about and demonstrating proper book handling behavior (e.g., flip pages sequentially, browses from left to right, etc.)', 8),
            ('reading', 'Interprets information from simple pictographs, maps, and other environmental print', 9),
            
            # LANGUAGE - Writing
            ('writing', 'Writes one\'s given name', 1),
            ('writing', 'Writes lower case and upper case letters', 2),
            ('writing', 'Express simple ideas through symbols (e.g., drawings, invented spelling)', 3),
            
            # MATHEMATICS
            ('math', 'Identifies colors', 1),
            ('math', 'Identifies shapes', 2),
            ('math', 'Sorts objects according to shape, size, and/or color', 3),
            ('math', 'Compares and arrange objects according to a specific attribute (e.g., size, length, quantity, or duration)', 4),
            ('math', 'Recognizes and extends patterns', 5),
            ('math', 'Tells the names of days in a week', 6),
            ('math', 'Tells the months of the year', 7),
            ('math', 'Distinguishes the time of day and tells time by the hour (using analog clock)', 8),
            ('math', 'Rote counts up to 20', 9),
            ('math', 'Counts objects up to 10', 10),
            ('math', 'Recognize numerals up to 10', 11),
            ('math', 'Writes numerals up 10', 12),
            ('math', 'Sequences numbers', 13),
            ('math', 'Identify the placement of objects (e.g. 1st, 2nd, 3rd, etc.) in a given set', 14),
            ('math', 'Solves simple addition problems', 15),
            ('math', 'Solves simple subtractions problems', 16),
            ('math', 'Groups sets of concrete objects of equal quantities up to 10 (i.e., beginning multiplication)', 17),
            ('math', 'Separates sets of concrete objects of equal quantities up to 10 (i.e., beginning division)', 18),
            ('math', 'Measures length, capacity, and mass of objects using nonstandard measuring tools', 19),
            ('math', 'Recognizes coins and bills (up to PHP 20)', 20),
            
            # UNDERSTANDING THE PHYSICAL AND NATURAL ENVIRONMENT
            ('science', 'Identifies body parts and their functions', 1),
            ('science', 'Records observations and data with pictures, numbers and/or symbols', 2),
            ('science', 'Identifies parts of plant and animals', 3),
            ('science', 'Classifies animals according to shared characteristics', 4),
            ('science', 'Describes the basic needs and ways to care for plants, animals and the environment', 5),
            ('science', 'Identify different kinds of weather', 6),
        ]
        
        created_count = 0
        for category, description, order in competencies:
            _, created = Competency.objects.get_or_create(
                category=category,
                description=description,
                defaults={'order': order}
            )
            if created:
                created_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} competencies')
        )