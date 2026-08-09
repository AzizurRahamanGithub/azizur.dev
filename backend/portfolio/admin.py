from django.contrib import admin
from .models import (
    SiteSettings, Skill, Hero, About, Project, Experience,
    Education, Achievement, BlogPost, Service, CaseStudy, ContactInfo, Course
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'years_experience')
    fieldsets = (
        ('General', {
            'fields': ('site_name', 'tagline', 'years_experience')
        }),
        ('Bio & Links', {
            'fields': ('bio', 'resume_url')
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'order')
    list_filter = ('category',)
    search_fields = ('name',)
    ordering = ('order', 'name')


@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('title',)
    fieldsets = (
        ('Main Content', {
            'fields': ('title', 'subtitle')
        }),
        ('Primary CTA', {
            'fields': ('cta_primary_text', 'cta_primary_link')
        }),
        ('Secondary CTA', {
            'fields': ('cta_secondary_text', 'cta_secondary_link')
        }),
    )


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('title',)
    fieldsets = (
        ('Content', {
            'fields': ('title', 'profile_photo', 'bio_paragraphs', 'achievements')
        }),
        ('Skills Display', {
            'fields': ('skills_display',)
        }),
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'featured', 'order')
    list_filter = ('category', 'featured', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('order', '-created_at')
    fieldsets = (
        ('Project Info', {
            'fields': ('title', 'description', 'category')
        }),
        ('Content', {
            'fields': ('tags', 'image')
        }),
        ('Links', {
            'fields': ('link', 'github_link')
        }),
        ('Display', {
            'fields': ('order', 'featured')
        }),
    )


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'start_date', 'is_current')
    list_filter = ('is_current', 'start_date', 'company')
    search_fields = ('title', 'company', 'description')
    fieldsets = (
        ('Position', {
            'fields': ('title', 'company', 'period')
        }),
        ('Details', {
            'fields': ('description', 'achievements')
        }),
        ('Dates', {
            'fields': ('start_date', 'end_date', 'is_current')
        }),
        ('Display', {
            'fields': ('order',)
        }),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution', 'start_date', 'is_current')
    list_filter = ('is_current', 'start_date')
    search_fields = ('degree', 'institution')
    ordering = ('-start_date',)
    fieldsets = (
        ('Education Details', {
            'fields': ('degree', 'institution', 'description')
        }),
        ('Dates', {
            'fields': ('start_date', 'end_date', 'is_current')
        }),
        ('Display', {
            'fields': ('order',)
        }),
    )


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'issuer', 'date', 'achievement_type')
    list_filter = ('achievement_type', 'date')
    search_fields = ('title', 'issuer', 'description')
    ordering = ('-date',)
    fieldsets = (
        ('Achievement Details', {
            'fields': ('title', 'description', 'issuer', 'achievement_type')
        }),
        ('Date', {
            'fields': ('date',)
        }),
        ('Display', {
            'fields': ('order',)
        }),
    )


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'featured', 'published', 'created_at')
    list_filter = ('published', 'featured', 'category', 'created_at')
    search_fields = ('title', 'content', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Post Info', {
            'fields': ('title', 'slug', 'category')
        }),
        ('Content', {
            'fields': ('excerpt', 'content', 'featured_image')
        }),
        ('Settings', {
            'fields': ('read_time', 'featured', 'published')
        }),
    )


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'order')
    ordering = ('order',)
    fieldsets = (
        ('Service Details', {
            'fields': ('title', 'description', 'icon', 'order')
        }),
    )


@admin.register(CaseStudy)
class CaseStudyAdmin(admin.ModelAdmin):
    list_display = ('title', 'client', 'featured', 'order')
    list_filter = ('featured', 'created_at', 'client')
    search_fields = ('title', 'client', 'description')
    ordering = ('order', '-created_at')
    fieldsets = (
        ('Case Study Info', {
            'fields': ('title', 'client', 'description')
        }),
        ('Details', {
            'fields': ('results', 'technologies', 'image', 'link')
        }),
        ('Display', {
            'fields': ('featured', 'order')
        }),
    )


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('email', 'phone', 'location')
    fieldsets = (
        ('Contact Details', {
            'fields': ('email', 'phone', 'location')
        }),
        ('Social Media', {
            'fields': ('github', 'linkedin', 'twitter')
        }),
    )

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'provider', 'category', 'progress', 'is_active', 'start_date')
    list_filter = ('is_active', 'category', 'start_date', 'provider')
    search_fields = ('title', 'provider', 'description')
    ordering = ('-is_active', 'order', '-start_date')
    fieldsets = (
        ('Course Details', {
            'fields': ('title', 'provider', 'description', 'category')
        }),
        ('Links & Media', {
            'fields': ('course_url', 'certificate_url', 'thumbnail')
        }),
        ('Progress', {
            'fields': ('progress', 'start_date', 'expected_end_date')
        }),
        ('Display', {
            'fields': ('is_active', 'order')
        }),
    )
