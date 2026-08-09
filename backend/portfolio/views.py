from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import (
    SiteSettings, Skill, Hero, About, Project, Experience,
    Education, Achievement, BlogPost, Service, CaseStudy, ContactInfo, Course
)
from .serializers import (
    SiteSettingsSerializer, SkillSerializer, HeroSerializer, AboutSerializer,
    ProjectSerializer, ExperienceSerializer, EducationSerializer, AchievementSerializer,
    BlogPostSerializer, ServiceSerializer, CaseStudySerializer, ContactInfoSerializer, CourseSerializer
)


class SiteSettingsViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for global site settings"""
    queryset = SiteSettings.objects.all()
    serializer_class = SiteSettingsSerializer
    
    @action(detail=False, methods=['get'])
    def current(self, request):
        settings = SiteSettings.objects.first()
        if settings:
            return Response(SiteSettingsSerializer(settings).data)
        return Response({}, status=status.HTTP_404_NOT_FOUND)


class SkillViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for skills"""
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer


class HeroViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for hero section"""
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer


class AboutViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for about section"""
    queryset = About.objects.all()
    serializer_class = AboutSerializer


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for projects with filtering"""
    queryset = Project.objects.filter(featured=True)
    serializer_class = ProjectSerializer
    
    def get_queryset(self):
        category = self.request.query_params.get('category')
        if category and category != 'all':
            return Project.objects.filter(category=category)
        return Project.objects.all().order_by('order')


class ExperienceViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for experience"""
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer


class EducationViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for education"""
    queryset = Education.objects.all()
    serializer_class = EducationSerializer


class AchievementViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for achievements"""
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for blog posts"""
    queryset = BlogPost.objects.filter(published=True)
    serializer_class = BlogPostSerializer
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        posts = BlogPost.objects.filter(published=True, featured=True)[:3]
        return Response(BlogPostSerializer(posts, many=True).data)


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for services"""
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer


class CaseStudyViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for case studies"""
    queryset = CaseStudy.objects.all()
    serializer_class = CaseStudySerializer


class ContactInfoViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for contact information"""
    queryset = ContactInfo.objects.all()
    serializer_class = ContactInfoSerializer

class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for active courses"""
    queryset = Course.objects.filter(is_active=True)
    serializer_class = CourseSerializer
    
    def get_queryset(self):
        return Course.objects.filter(is_active=True).order_by('order', '-start_date')
