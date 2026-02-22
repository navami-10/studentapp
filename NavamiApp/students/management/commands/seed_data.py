from django.core.management.base import BaseCommand
from students.models import Student, Achievement, Category
from django.contrib.auth.models import User
from faker import Faker
import random
from datetime import timedelta

class Command(BaseCommand):
    help = 'Seeds the database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Clearing existing data...')
        Student.objects.all().delete()
        Achievement.objects.all().delete()
        Category.objects.all().delete()
        User.objects.filter(username='admin').delete()

        self.stdout.write('Creating superuser...')
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')

        self.stdout.write('Creating categories...')
        categories = ['Sports', 'Academic', 'Arts', 'Cultural', 'Technical']
        category_objs = [Category.objects.create(name=c) for c in categories]

        self.stdout.write('Seeding students...')
        fake = Faker('en_IN')
        
        kerala_first_names = [
            'Rahul', 'Anjali', 'Arjun', 'Sneha', 'Vishnu', 'Lakshmi', 'Adithya', 'Parvathy',
            'Siddharth', 'Meera', 'Gokul', 'Kavya', 'Pranav', 'Nandana', 'Aravind', 'Gayathri',
            'Harish', 'Ammu', 'Nithin', 'Devika', 'Akhil', 'Malavika', 'Jithin', 'Keerthy',
            'Sreehari', 'Aswathy', 'Abhijith', 'Sandra', 'Midhun', 'Gopika', 'Mohammed', 'Fathima',
            'Joseph', 'Mary', 'Thomas', 'Ann'
        ]
        kerala_surnames = [
            'Nair', 'Menon', 'Pillai', 'Warrier', 'Nambiar', 'Kurian', 'Varghese', 'Thomas',
            'Mathew', 'George', 'Joseph', 'Panicker', 'Moopan', 'Rao', 'Iyer', 'Dev', 'Kumar',
            'Raj', 'Krishna'
        ]
        
        departments = ['Computer Science', 'Electronics', 'Mechanical', 'Civil', 'Information Technology']
        courses = ['B.Tech', 'M.Tech', 'BCA', 'MCA']

        students = []
        for i in range(50):
            first_name = random.choice(kerala_first_names)
            last_name = random.choice(kerala_surnames)
            name = f"{first_name} {last_name}"
            
            student = Student.objects.create(
                name=name,
                email=f"{first_name.lower()}.{last_name.lower()}@example.com",
                register_number=f"REG{2024000+i}",
                course=random.choice(courses),
                batch=f"2022-{random.choice(['2026', '2024'])}",
                department=random.choice(departments),
                status=random.choice(['Active', 'Active', 'Active', 'Inactive'])
            )
            students.append(student)

        self.stdout.write('Seeding achievements...')
        achievement_titles = [
            'First Prize in Coding', 'Best Project Award', 'Published a Paper',
            'Volunteered for NSS', 'Won Debate Competition', 'Sports Meet Winner',
            'Hackathon Runner-up', 'Best Outgoing Student', 'Arts Fest Winner',
            'Quiz Competition Winner'
        ]

        for student in students:
            # Create 2 achievements per student
            for _ in range(2):
                Achievement.objects.create(
                    student=student,
                    title=random.choice(achievement_titles),
                    description=fake.paragraph(nb_sentences=2),
                    category=random.choice(category_objs),
                    date=fake.date_between(start_date='-2y', end_date='today'),
                    status=random.choice(['Pending', 'Approved', 'Rejected'])
                )

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with 50 students and achievements!'))
