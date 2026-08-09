import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')
django.setup()

from portfolio.models import Course

# Clear existing courses
Course.objects.all().delete()

courses_data = [
    {
        'title': 'Advanced React 18 - The Complete Guide',
        'provider': 'Udemy',
        'description': 'Master advanced React concepts including hooks, context API, performance optimization, and state management patterns.',
        'course_url': 'https://udemy.com/course/react-course',
        'category': 'web-dev',
        'progress': 75,
        'start_date': datetime.now() - timedelta(days=45),
        'expected_end_date': datetime.now() + timedelta(days=15),
        'is_active': True,
        'order': 1,
    },
    {
        'title': 'Machine Learning with Python',
        'provider': 'Coursera',
        'description': 'Learn machine learning fundamentals with Python, including supervised and unsupervised learning algorithms.',
        'course_url': 'https://coursera.org/ml-python',
        'category': 'ai-ml',
        'progress': 45,
        'start_date': datetime.now() - timedelta(days=20),
        'expected_end_date': datetime.now() + timedelta(days=40),
        'is_active': True,
        'order': 2,
    },
    {
        'title': 'Next.js 14 & TypeScript - Complete Guide',
        'provider': 'Udemy',
        'description': 'Build production-ready applications with Next.js 14, App Router, TypeScript, and modern development practices.',
        'course_url': 'https://udemy.com/course/nextjs-typescript',
        'category': 'web-dev',
        'progress': 60,
        'start_date': datetime.now() - timedelta(days=30),
        'expected_end_date': datetime.now() + timedelta(days=30),
        'is_active': True,
        'order': 3,
    },
    {
        'title': 'DevOps with Docker & Kubernetes',
        'provider': 'Linux Academy',
        'description': 'Master containerization and orchestration with Docker and Kubernetes for cloud-native applications.',
        'course_url': 'https://linuxacademy.com/devops-course',
        'category': 'devops',
        'progress': 35,
        'start_date': datetime.now() - timedelta(days=14),
        'expected_end_date': datetime.now() + timedelta(days=46),
        'is_active': True,
        'order': 4,
    },
]

for course_data in courses_data:
    Course.objects.create(**course_data)
    print(f"Created course: {course_data['title']}")

print(f"\nTotal courses created: {Course.objects.count()}")
