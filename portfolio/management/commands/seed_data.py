from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from portfolio.models import (
    Profile, Skill, Project, Experience,
    Certification, Leadership, Interest
)


class Command(BaseCommand):
    help = 'Seed the database with real portfolio data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database with real data...')

        # Create superuser if not exists
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', '2200032443cseh@gmail.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin / admin123'))

        # Profile
        profile, created = Profile.objects.get_or_create(
            id=1,
            defaults={
                'full_name': 'NAVULURI HARSHAVARDHAN',
                'tagline': 'Computer Science Engineering Student',
                'bio': (
                    'Computer Science Engineering student with strong foundation in Java, '
                    'Spring Boot, React.js, and MySQL. Passionate about building scalable '
                    'real-world applications and solving problems with clean logic.'
                ),
                'email': '2200032443cseh@gmail.com',
                'phone': '9515719385',
                'location': 'Vijayawada, India',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Created profile'))
        else:
            profile.full_name = 'NAVULURI HARSHAVARDHAN'
            profile.tagline = 'Computer Science Engineering Student'
            profile.bio = (
                'Computer Science Engineering student with strong foundation in Java, '
                'Spring Boot, React.js, and MySQL. Passionate about building scalable '
                'real-world applications and solving problems with clean logic.'
            )
            profile.email = '2200032443cseh@gmail.com'
            profile.phone = '9515719385'
            profile.location = 'Vijayawada, India'
            profile.save()
            self.stdout.write(self.style.SUCCESS('Updated profile'))

        # Clear existing skills and recreate
        Skill.objects.all().delete()
        skills_data = [
            ('Java', 'languages', 1),
            ('C', 'languages', 2),
            ('React.js', 'frontend', 1),
            ('JavaScript (ES6+)', 'frontend', 2),
            ('HTML5', 'frontend', 3),
            ('CSS3', 'frontend', 4),
            ('Java', 'backend', 1),
            ('Spring Boot', 'backend', 2),
            ('REST APIs', 'backend', 3),
            ('MySQL', 'databases', 1),
            ('MongoDB', 'databases', 2),
            ('Git', 'tools', 1),
            ('GitHub', 'tools', 2),
            ('OOP', 'concepts', 1),
            ('SDLC', 'concepts', 2),
            ('Testing', 'concepts', 3),
        ]
        for name, cat, order in skills_data:
            Skill.objects.create(name=name, category=cat, order=order)
        self.stdout.write(self.style.SUCCESS('Created skills'))

        # Clear existing projects and recreate
        Project.objects.all().delete()
        Project.objects.create(
            title='Learning Management System',
            slug='learning-management-system',
            short_description='Role-based system with authentication and progress tracking',
            description=(
                'A comprehensive Learning Management System built with Spring Boot and React.js. '
                'Features role-based access control with secure authentication, allowing different '
                'user types to interact with the platform appropriately. Includes progress tracking '
                'for learners, course enrollment functionality, and full content management features '
                'for instructors and administrators. The system provides a seamless experience for '
                'managing educational content and tracking student progress.'
            ),
            technologies='Spring Boot, React.js, MySQL',
            status='published',
            featured=True,
            order=1,
        )
        Project.objects.create(
            title='BMI Calculator with Diet Recommendation',
            slug='bmi-calculator-diet-recommendation',
            short_description='Calculates BMI and provides personalized diet plans with JWT authentication',
            description=(
                'A health-focused web application that calculates Body Mass Index (BMI) based on '
                'user input and provides personalized diet recommendations. Built with Spring Boot '
                'backend and React.js frontend, the application uses MySQL for data persistence. '
                'Features secure JWT-based authentication to protect user data and maintain session '
                'security. The diet recommendation engine generates customized meal plans based on '
                'the calculated BMI category and user preferences.'
            ),
            technologies='Spring Boot, React.js, MySQL, JWT',
            status='published',
            featured=True,
            order=2,
        )
        self.stdout.write(self.style.SUCCESS('Created projects'))

        # Clear existing education and recreate
        Experience.objects.all().delete()
        Experience.objects.create(
            title='B-Tech Computer Science',
            institution='KL University',
            description='CGPA: 9.2',
            start_year='2022',
            end_year='2026',
            order=1,
        )
        self.stdout.write(self.style.SUCCESS('Created education'))

        # Clear existing certifications and recreate
        Certification.objects.all().delete()
        certifications_data = [
            ('Fintech Professional Certificate', '', '', 1),
            ('Red Hat Certified Enterprise Application Developer', '', '', 2),
            ('Oracle Certified Professional: Java SE 11 Developer', '', '', 3),
        ]
        for name, issuer, year, order in certifications_data:
            Certification.objects.create(
                name=name, issuer=issuer, year=year, order=order
            )
        self.stdout.write(self.style.SUCCESS('Created certifications'))

        # Clear existing leadership and recreate
        Leadership.objects.all().delete()
        Leadership.objects.create(
            role='Core Member',
            organization='TIF Innovation Club',
            description='Organized national-level tech and non-tech events.',
            is_current=True,
            order=1,
        )
        self.stdout.write(self.style.SUCCESS('Created leadership'))

        # Clear existing interests and recreate
        Interest.objects.all().delete()
        interests_data = [
            ('Cricket', '', 1),
            ('Online Games', '', 2),
            ('Reading Novels (Twisted Series)', '', 3),
        ]
        for name, icon, order in interests_data:
            Interest.objects.create(name=name, icon=icon, order=order)
        self.stdout.write(self.style.SUCCESS('Created interests'))

        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS('=' * 50))
        self.stdout.write(self.style.SUCCESS('Database seeded with real data.'))
        self.stdout.write(self.style.SUCCESS('=' * 50))
        self.stdout.write('')
        self.stdout.write(self.style.WARNING('Dashboard login: admin / admin123'))
        self.stdout.write(self.style.WARNING('Dashboard: http://localhost:8000/dashboard/'))
        self.stdout.write(self.style.WARNING('Portfolio:  http://localhost:8000/'))
