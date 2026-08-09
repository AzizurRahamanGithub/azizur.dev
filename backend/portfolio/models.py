from django.db import models
from django.core.validators import URLValidator


class SiteSettings(models.Model):
    """Global site settings and metadata"""
    site_name = models.CharField(max_length=255, default="Azizur Rahaman")
    tagline = models.CharField(max_length=255, help_text="Short tagline under the name")
    bio = models.TextField(help_text="Full biography")
    years_experience = models.IntegerField(default=5)
    resume_url = models.URLField(blank=True, help_text="Link to resume PDF")
    
    class Meta:
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Global Settings"


class Skill(models.Model):
    """Skills/Technologies"""
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(
        max_length=50,
        choices=[
            ('frontend', 'Frontend'),
            ('backend', 'Backend'),
            ('tools', 'Tools & Platforms'),
            ('other', 'Other'),
        ],
        default='tools'
    )
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Hero(models.Model):
    """Hero section content"""
    title = models.CharField(max_length=255, default="Crafting Digital Experiences")
    subtitle = models.TextField(default="Full stack developer specializing in interactive web experiences")
    cta_primary_text = models.CharField(max_length=100, default="View My Work")
    cta_primary_link = models.CharField(max_length=255, default="#projects")
    cta_secondary_text = models.CharField(max_length=100, default="Get In Touch")
    cta_secondary_link = models.CharField(max_length=255, default="#contact")
    
    class Meta:
        verbose_name_plural = "Hero Section"

    def __str__(self):
        return "Hero Section"


class About(models.Model):
    """About section content"""
    title = models.CharField(max_length=255, default="About Me")
    profile_photo = models.ImageField(upload_to='profile/', null=True, blank=True, help_text="Upload your profile photo")
    bio_paragraphs = models.TextField(help_text="Enter paragraphs separated by [NEW_PARA]")
    achievements = models.TextField(help_text="Enter achievements, one per line")
    skills_display = models.ManyToManyField(Skill, blank=True)
    
    class Meta:
        verbose_name_plural = "About Section"

    def __str__(self):
        return "About Section"


class Project(models.Model):
    """Portfolio projects"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(
        max_length=50,
        choices=[
            ('full-stack', 'Full Stack'),
            ('frontend', 'Frontend'),
            ('backend', 'Backend'),
        ]
    )
    tags = models.CharField(max_length=500, help_text="Comma-separated tags")
    image = models.ImageField(upload_to='projects/', null=True, blank=True, help_text="Project thumbnail image")
    link = models.URLField(blank=True, help_text="Live project link")
    github_link = models.URLField(blank=True, help_text="GitHub repository link")
    order = models.IntegerField(default=0)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class Experience(models.Model):
    """Work experience"""
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    period = models.CharField(max_length=100, help_text="e.g., 2022 - Present")
    description = models.TextField()
    achievements = models.TextField(help_text="Enter achievements, one per line")
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True, help_text="Leave blank if current")
    is_current = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.title} at {self.company}"


class Education(models.Model):
    """Education information"""
    degree = models.CharField(max_length=255)
    institution = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    is_current = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Achievement(models.Model):
    """Achievements and awards"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    issuer = models.CharField(max_length=255)
    date = models.DateField()
    achievement_type = models.CharField(
        max_length=50,
        choices=[
            ('award', 'Award'),
            ('certification', 'Certification'),
            ('competition', 'Competition'),
            ('recognition', 'Recognition'),
        ]
    )
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.title} - {self.issuer}"


class BlogPost(models.Model):
    """Blog posts"""
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    excerpt = models.CharField(max_length=500)
    content = models.TextField()
    featured_image = models.ImageField(upload_to='blog/', null=True, blank=True, help_text="Blog featured image")
    category = models.CharField(max_length=100, blank=True)
    read_time = models.IntegerField(default=5, help_text="Estimated read time in minutes")
    featured = models.BooleanField(default=False)
    published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Service(models.Model):
    """Services offered by agency"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    icon = models.CharField(max_length=100, blank=True, help_text="Icon name or emoji")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class CaseStudy(models.Model):
    """Case studies for agency"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    client = models.CharField(max_length=255)
    results = models.TextField(help_text="Key results, one per line")
    image = models.ImageField(upload_to='case-studies/', null=True, blank=True, help_text="Case study thumbnail")
    technologies = models.CharField(max_length=500, help_text="Comma-separated")
    link = models.URLField(blank=True, help_text="Case study or project link")
    featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class ContactInfo(models.Model):
    """Contact information"""
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=255, blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)

    class Meta:
        verbose_name_plural = "Contact Info"

    def __str__(self):
        return self.email


class Course(models.Model):
    """Online courses currently taking"""
    title = models.CharField(max_length=255)
    provider = models.CharField(max_length=255, help_text="e.g., Udemy, Coursera, etc.")
    description = models.TextField()
    course_url = models.URLField(blank=True, help_text="Link to course")
    certificate_url = models.URLField(blank=True, help_text="Link to certificate (if available)")
    thumbnail = models.ImageField(upload_to='courses/', null=True, blank=True, help_text="Course thumbnail image")
    category = models.CharField(
        max_length=100,
        choices=[
            ('web-dev', 'Web Development'),
            ('mobile-dev', 'Mobile Development'),
            ('data-science', 'Data Science'),
            ('ai-ml', 'AI & Machine Learning'),
            ('devops', 'DevOps'),
            ('design', 'Design'),
            ('other', 'Other'),
        ],
        default='web-dev'
    )
    progress = models.IntegerField(default=0, help_text="Progress percentage (0-100)")
    start_date = models.DateField()
    expected_end_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True, help_text="Currently taking this course")
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_active', 'order', '-start_date']

    def __str__(self):
        return f"{self.title} - {self.provider}"
