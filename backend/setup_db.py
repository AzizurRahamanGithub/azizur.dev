#!/usr/bin/env python
"""
Complete database setup script for Portfolio Backend
Run this after installing requirements.txt
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from django.core.management import call_command
from portfolio.models import (
    HeroSection, About, Skill, Project, Experience, 
    Education, Achievement, BlogPost, Course
)

def setup_database():
    print("=" * 60)
    print("PORTFOLIO BACKEND - COMPLETE DATABASE SETUP")
    print("=" * 60)
    
    # Step 1: Run migrations
    print("\n[1/4] Running database migrations...")
    try:
        call_command('migrate')
        print("✓ Migrations completed successfully")
    except Exception as e:
        print(f"✗ Migration error: {e}")
        return False
    
    # Step 2: Clear existing data
    print("\n[2/4] Clearing existing data...")
    try:
        HeroSection.objects.all().delete()
        About.objects.all().delete()
        Skill.objects.all().delete()
        Project.objects.all().delete()
        Experience.objects.all().delete()
        Education.objects.all().delete()
        Achievement.objects.all().delete()
        BlogPost.objects.all().delete()
        Course.objects.all().delete()
        print("✓ Data cleared")
    except Exception as e:
        print(f"✗ Clear error: {e}")
    
    # Step 3: Create sample data
    print("\n[3/4] Creating sample data...")
    try:
        # Hero Section
        HeroSection.objects.create(
            title="Hi, I'm Azizur Rahaman",
            subtitle="Full-Stack Developer & Digital Innovator",
            cta_text="View My Work",
            cta_link="/#projects"
        )
        
        # About
        About.objects.create(
            title="About Me",
            bio="I'm a passionate full-stack developer with expertise in modern web technologies. I create beautiful, functional applications that solve real-world problems.",
            years_experience=5,
            resume_link="https://example.com/resume.pdf"
        )
        
        # Skills
        skills_data = [
            ("Frontend Development", "React, Next.js, TypeScript, Tailwind CSS"),
            ("Backend Development", "Django, DRF, Python, Node.js"),
            ("Databases", "PostgreSQL, MongoDB, SQLite"),
            ("Tools", "Git, Docker, Linux, AWS"),
        ]
        
        for i, (category, name) in enumerate(skills_data):
            Skill.objects.create(
                name=name,
                category=category,
                proficiency=85,
                order=i
            )
        
        # Projects
        projects_data = [
            {
                "title": "E-Commerce Dashboard",
                "description": "A comprehensive admin dashboard for e-commerce management",
                "technologies": "React, Node.js, MongoDB",
                "category": "fullstack",
                "featured": True,
                "live_link": "https://example-ecommerce.com",
                "github_link": "https://github.com/example/ecommerce"
            },
            {
                "title": "3D Product Viewer",
                "description": "Interactive 3D product visualization tool",
                "technologies": "Three.js, React, WebGL",
                "category": "frontend",
                "featured": True,
                "live_link": "https://example-3d.com",
                "github_link": "https://github.com/example/3d-viewer"
            },
            {
                "title": "Analytics Platform",
                "description": "Real-time analytics and reporting platform",
                "technologies": "Django, React, PostgreSQL",
                "category": "fullstack",
                "live_link": "https://example-analytics.com",
                "github_link": "https://github.com/example/analytics"
            },
        ]
        
        for i, proj in enumerate(projects_data):
            proj['order'] = i
            Project.objects.create(**proj)
        
        # Experience
        experience_data = [
            {
                "title": "Senior Developer",
                "company": "Tech Company",
                "description": "Led development of web applications, mentored junior developers",
                "start_date": "2022-01-01",
                "is_current": True,
            },
            {
                "title": "Full Stack Developer",
                "company": "Startup Inc",
                "description": "Developed and maintained multiple web applications",
                "start_date": "2020-06-01",
                "end_date": "2021-12-31",
            },
        ]
        
        for i, exp in enumerate(experience_data):
            from datetime import datetime
            exp['start_date'] = datetime.strptime(exp['start_date'], '%Y-%m-%d').date()
            if exp.get('end_date'):
                exp['end_date'] = datetime.strptime(exp['end_date'], '%Y-%m-%d').date()
            exp['order'] = i
            Experience.objects.create(**exp)
        
        # Education
        from datetime import datetime
        Education.objects.create(
            degree="Bachelor of Computer Science",
            institution="University Name",
            description="Specialized in Web Development and Software Engineering",
            start_date=datetime(2018, 9, 1).date(),
            end_date=datetime(2022, 6, 1).date(),
            order=0
        )
        
        # Achievements
        Achievement.objects.create(
            title="Best Developer Award",
            description="Awarded for outstanding web development",
            category="award",
            date=datetime(2023, 6, 15).date(),
            order=0
        )
        
        # Blog Posts
        BlogPost.objects.create(
            title="Getting Started with React",
            excerpt="Learn the basics of React in this comprehensive guide",
            content="Full blog content here...",
            category="Technology",
            read_time=5,
            featured=True,
            status="published"
        )
        
        # Courses
        Course.objects.create(
            title="Advanced React Patterns",
            provider="Udemy",
            description="Master advanced React patterns and best practices",
            category="Frontend",
            course_url="https://example.com/course",
            progress=85,
            is_active=True,
            order=0
        )
        
        print("✓ Sample data created")
    except Exception as e:
        print(f"✗ Data creation error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Step 4: Summary
    print("\n[4/4] Setup complete!")
    print("\n" + "=" * 60)
    print("DATABASE SETUP SUCCESSFUL")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run: python manage.py createsuperuser")
    print("2. Run: python manage.py runserver")
    print("3. Visit: http://localhost:8000/admin")
    print("4. Access Frontend: http://localhost:3000")
    print("=" * 60)
    return True

if __name__ == '__main__':
    success = setup_database()
    sys.exit(0 if success else 1)
