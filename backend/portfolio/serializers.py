from rest_framework import serializers
from .models import (
    SiteSettings, Skill, Hero, About, Project, Experience,
    Education, Achievement, BlogPost, Service, CaseStudy, ContactInfo, Course
)


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name', 'category']


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = '__all__'


class HeroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hero
        fields = '__all__'


class AboutSerializer(serializers.ModelSerializer):
    skills_display = SkillSerializer(many=True, read_only=True)
    profile_photo = serializers.SerializerMethodField()
    
    def get_profile_photo(self, obj):
        if obj.profile_photo:
            return self.context['request'].build_absolute_uri(obj.profile_photo.url) if 'request' in self.context else obj.profile_photo.url
        return None
    
    class Meta:
        model = About
        fields = ['id', 'title', 'profile_photo', 'bio_paragraphs', 'achievements', 'skills_display']


class ProjectSerializer(serializers.ModelSerializer):
    tags_list = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()
    
    def get_tags_list(self, obj):
        return [tag.strip() for tag in obj.tags.split(',')]
    
    def get_image(self, obj):
        if obj.image:
            return self.context['request'].build_absolute_uri(obj.image.url) if 'request' in self.context else obj.image.url
        return None
    
    class Meta:
        model = Project
        fields = ['id', 'title', 'description', 'category', 'tags', 'tags_list', 'image', 'link', 'github_link', 'featured']


class ExperienceSerializer(serializers.ModelSerializer):
    achievements_list = serializers.SerializerMethodField()
    
    def get_achievements_list(self, obj):
        return [a.strip() for a in obj.achievements.split('\n') if a.strip()]
    
    class Meta:
        model = Experience
        fields = ['id', 'title', 'company', 'period', 'description', 'achievements', 'achievements_list', 'is_current', 'start_date', 'end_date']


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = ['id', 'degree', 'institution', 'start_date', 'end_date', 'description', 'is_current']


class AchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = ['id', 'title', 'description', 'issuer', 'date', 'achievement_type']


class BlogPostSerializer(serializers.ModelSerializer):
    featured_image = serializers.SerializerMethodField()
    
    def get_featured_image(self, obj):
        if obj.featured_image:
            return self.context['request'].build_absolute_uri(obj.featured_image.url) if 'request' in self.context else obj.featured_image.url
        return None
    
    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'slug', 'excerpt', 'content', 'featured_image', 'category', 'read_time', 'featured', 'created_at', 'published']


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'title', 'description', 'icon']


class CaseStudySerializer(serializers.ModelSerializer):
    results_list = serializers.SerializerMethodField()
    technologies_list = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()
    
    def get_results_list(self, obj):
        return [r.strip() for r in obj.results.split('\n') if r.strip()]
    
    def get_technologies_list(self, obj):
        return [t.strip() for t in obj.technologies.split(',') if t.strip()]
    
    def get_image(self, obj):
        if obj.image:
            return self.context['request'].build_absolute_uri(obj.image.url) if 'request' in self.context else obj.image.url
        return None
    
    class Meta:
        model = CaseStudy
        fields = ['id', 'title', 'description', 'client', 'results', 'results_list', 'image', 'technologies', 'technologies_list', 'link', 'featured']


class ContactInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInfo
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    thumbnail = serializers.SerializerMethodField()
    
    def get_thumbnail(self, obj):
        if obj.thumbnail:
            return self.context['request'].build_absolute_uri(obj.thumbnail.url) if 'request' in self.context else obj.thumbnail.url
        return None
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'provider', 'description', 'course_url', 'certificate_url', 'thumbnail', 'category', 'progress', 'start_date', 'expected_end_date', 'is_active']
