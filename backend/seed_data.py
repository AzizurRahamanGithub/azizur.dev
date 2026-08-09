import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')
django.setup()

from django.utils import timezone
from datetime import datetime, timedelta
from portfolio.models import (
    SiteSettings, Skill, Hero, About, Project, Experience,
    Education, Achievement, BlogPost, Service, CaseStudy, ContactInfo
)

def seed_database():
    """Seed the database with sample data"""
    
    # Clear existing data
    print("Clearing existing data...")
    Project.objects.all().delete()
    Experience.objects.all().delete()
    BlogPost.objects.all().delete()
    Achievement.objects.all().delete()
    Education.objects.all().delete()
    Skill.objects.all().delete()
    About.objects.all().delete()
    Hero.objects.all().delete()
    SiteSettings.objects.all().delete()
    Service.objects.all().delete()
    CaseStudy.objects.all().delete()
    ContactInfo.objects.all().delete()

    # Site Settings
    print("Creating site settings...")
    SiteSettings.objects.create(
        site_name="Azizur Rahaman",
        tagline="Full Stack Developer & Agency Founder",
        bio="I'm a passionate full-stack developer with 5+ years of experience building scalable web applications. Founder of Softimize, a digital agency specializing in web development and design.",
        years_experience=5,
        resume_url="https://example.com/resume.pdf"
    )

    # Hero Section
    print("Creating hero section...")
    Hero.objects.create(
        title="Crafting Digital Experiences",
        subtitle="Full stack developer specializing in interactive web experiences and scalable backends",
        cta_primary_text="View My Work",
        cta_primary_link="#projects",
        cta_secondary_text="Get In Touch",
        cta_secondary_link="#contact"
    )

    # About Section
    print("Creating about section...")
    About.objects.create(
        title="About Me",
        bio_paragraphs="I'm Azizur Rahaman, a passionate full stack developer with a deep love for crafting beautiful, performant digital experiences. With 5+ years of industry experience, I've worked with startups and enterprises to build innovative solutions.[NEW_PARA]Currently, I'm focused on building cutting-edge web applications and leading Softimize, my digital agency. I specialize in modern web technologies like React, Node.js, Django, and cloud infrastructure.",
        achievements="5+ years professional experience\nFounder of Softimize Digital Agency\nOpen source contributor\nMentoring junior developers\nBuilt 50+ web applications"
    )

    # Skills
    print("Creating skills...")
    frontend_skills = [
        "React.js", "Next.js", "TypeScript", "Tailwind CSS", "Vue.js"
    ]
    backend_skills = [
        "Node.js", "Django", "Python", "PostgreSQL", "MongoDB"
    ]
    tools_skills = [
        "Docker", "AWS", "Git", "Figma", "GraphQL"
    ]

    for idx, skill in enumerate(frontend_skills):
        Skill.objects.create(name=skill, category='frontend', order=idx)
    for idx, skill in enumerate(backend_skills):
        Skill.objects.create(name=skill, category='backend', order=idx)
    for idx, skill in enumerate(tools_skills):
        Skill.objects.create(name=skill, category='tools', order=idx)

    # Projects
    print("Creating projects...")
    projects_data = [
        {
            "title": "E-Commerce Platform",
            "description": "A full-stack e-commerce platform built with React, Node.js, and PostgreSQL. Features include product catalog, shopping cart, payment integration with Stripe, and admin dashboard.",
            "category": "full-stack",
            "tags": "React, Node.js, PostgreSQL, Stripe, Redux",
            "link": "https://example-ecommerce.com",
            "github_link": "https://github.com/azizur/ecommerce",
            "featured": True,
            "order": 1
        },
        {
            "title": "3D Product Viewer",
            "description": "An interactive 3D product viewer using Three.js and WebGL. Allows users to rotate, zoom, and inspect products in 3D with realistic lighting and materials.",
            "category": "frontend",
            "tags": "Three.js, React, WebGL, Canvas",
            "link": "https://example-3d.com",
            "github_link": "https://github.com/azizur/3d-viewer",
            "featured": True,
            "order": 2
        },
        {
            "title": "Real-time Analytics Dashboard",
            "description": "A comprehensive real-time analytics dashboard for monitoring application metrics. Built with React, WebSockets, and data visualization libraries.",
            "category": "full-stack",
            "tags": "React, D3.js, WebSockets, Node.js, MongoDB",
            "link": "https://example-analytics.com",
            "github_link": "https://github.com/azizur/analytics",
            "featured": True,
            "order": 3
        },
        {
            "title": "REST API Documentation Tool",
            "description": "An interactive API documentation generator that creates beautiful, searchable docs from OpenAPI specs. Includes code examples and live API testing.",
            "category": "backend",
            "tags": "Django, FastAPI, OpenAPI, Python",
            "link": "https://example-api-docs.com",
            "github_link": "https://github.com/azizur/api-docs",
            "featured": False,
            "order": 4
        },
        {
            "title": "Animation Effects Library",
            "description": "A lightweight JavaScript library for creating smooth, performant animations. Supports scroll-triggered animations, timeline controls, and easy integration.",
            "category": "frontend",
            "tags": "JavaScript, GSAP, Animation, Performance",
            "link": "https://example-animations.com",
            "github_link": "https://github.com/azizur/animation-lib",
            "featured": False,
            "order": 5
        },
        {
            "title": "Social Network Application",
            "description": "A modern social network platform with real-time messaging, feed updates, and user interactions. Built with React Native for mobile and Node.js for backend.",
            "category": "full-stack",
            "tags": "React Native, Node.js, Socket.io, MongoDB",
            "link": "https://example-social.com",
            "github_link": "https://github.com/azizur/social-app",
            "featured": False,
            "order": 6
        },
    ]

    for proj_data in projects_data:
        Project.objects.create(**proj_data)

    # Experience
    print("Creating work experience...")
    experience_data = [
        {
            "title": "Senior Full Stack Developer",
            "company": "Tech Innovations Inc.",
            "period": "2022 - Present",
            "description": "Leading development of enterprise-scale web applications serving 100K+ users. Architecting microservices and implementing CI/CD pipelines.",
            "achievements": "Reduced API response time by 60%\nLed team of 5 developers\nImplemented automated testing reducing bugs by 40%\nBuilt scalable payment system handling 10K transactions/day",
            "start_date": datetime(2022, 1, 15),
            "end_date": None,
            "is_current": True,
            "order": 1
        },
        {
            "title": "Full Stack Developer",
            "company": "Digital Solutions Ltd.",
            "period": "2020 - 2021",
            "description": "Developed and maintained multiple client projects using React and Django. Collaborated with designers and product managers on feature implementation.",
            "achievements": "Launched 12 successful projects\nMentored 3 junior developers\nImplemented real-time features using WebSockets\nOptimized database queries improving performance by 50%",
            "start_date": datetime(2020, 3, 1),
            "end_date": datetime(2021, 12, 31),
            "is_current": False,
            "order": 2
        },
        {
            "title": "Junior Web Developer",
            "company": "StartUp Hub",
            "period": "2019 - 2020",
            "description": "Built responsive web interfaces and contributed to backend API development. Worked on mobile-first design and cross-browser compatibility.",
            "achievements": "Built 5 client websites\nLearned React and modern JavaScript\nImplemented responsive designs\nContributed to open source projects",
            "start_date": datetime(2019, 6, 1),
            "end_date": datetime(2020, 2, 29),
            "is_current": False,
            "order": 3
        },
    ]

    for exp_data in experience_data:
        Experience.objects.create(**exp_data)

    # Education
    print("Creating education...")
    education_data = [
        {
            "degree": "Bachelor of Science in Computer Science",
            "institution": "State University",
            "start_date": datetime(2015, 9, 1),
            "end_date": datetime(2019, 5, 30),
            "description": "Graduated with honors. Focused on software engineering, databases, and web development.",
            "is_current": False,
            "order": 1
        },
        {
            "degree": "Full Stack Web Development Bootcamp",
            "institution": "Coding Academy",
            "start_date": datetime(2019, 1, 1),
            "end_date": datetime(2019, 5, 31),
            "description": "Intensive 16-week bootcamp covering modern web development technologies and best practices.",
            "is_current": False,
            "order": 2
        },
    ]

    for edu_data in education_data:
        Education.objects.create(**edu_data)

    # Achievements
    print("Creating achievements...")
    achievement_data = [
        {
            "title": "Best Technical Solution",
            "description": "Recognized for implementing an innovative microservices architecture that improved system scalability.",
            "issuer": "TechAward 2023",
            "date": datetime(2023, 11, 15),
            "achievement_type": "award",
            "order": 1
        },
        {
            "title": "AWS Certified Solutions Architect",
            "description": "Professional level certification in AWS cloud services and architecture.",
            "issuer": "Amazon Web Services",
            "date": datetime(2023, 6, 20),
            "achievement_type": "certification",
            "order": 2
        },
        {
            "title": "Web Development Hackathon Winner",
            "description": "Won first place in a 48-hour hackathon for building an innovative real-time collaboration tool.",
            "issuer": "Code Sprint 2023",
            "date": datetime(2023, 4, 10),
            "achievement_type": "competition",
            "order": 3
        },
    ]

    for ach_data in achievement_data:
        Achievement.objects.create(**ach_data)

    # Blog Posts
    print("Creating blog posts...")
    blog_data = [
        {
            "title": "Building Interactive 3D Web Experiences with Three.js",
            "slug": "3d-web-experiences-threejs",
            "excerpt": "Learn how to create stunning 3D visualizations on the web using Three.js. A comprehensive guide to getting started with WebGL.",
            "content": "Three.js is a powerful JavaScript library that simplifies WebGL programming. In this article, we'll explore the fundamentals of 3D graphics on the web and build an interactive 3D scene.",
            "category": "Tutorial",
            "read_time": 8,
            "featured": True,
            "published": True
        },
        {
            "title": "Optimizing React Performance: From Theory to Practice",
            "slug": "react-performance-optimization",
            "excerpt": "Dive deep into React optimization techniques. Discover memoization, code splitting, and profiling strategies that actually work.",
            "content": "React performance optimization is crucial for large-scale applications. Learn practical techniques to measure and improve your React app's performance.",
            "category": "Technical",
            "read_time": 10,
            "featured": True,
            "published": True
        },
        {
            "title": "The Future of Web Animation: GSAP vs Native APIs",
            "slug": "web-animation-comparison",
            "excerpt": "Comparing popular animation libraries and native browser APIs. Which one should you choose for your next project?",
            "content": "There are many ways to animate on the web. Let's compare GSAP, Framer Motion, and native APIs to help you choose the best tool.",
            "category": "Comparison",
            "read_time": 6,
            "featured": True,
            "published": True
        },
    ]

    for blog_data_item in blog_data:
        BlogPost.objects.create(**blog_data_item)

    # Contact Info
    print("Creating contact info...")
    ContactInfo.objects.create(
        email="contact@azizur.dev",
        phone="+1 (555) 123-4567",
        location="San Francisco, CA",
        github="https://github.com/azizur",
        linkedin="https://linkedin.com/in/azizur",
        twitter="https://twitter.com/azizur"
    )

    print("✅ Database seeded successfully!")

if __name__ == "__main__":
    seed_database()
