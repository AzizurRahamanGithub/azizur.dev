"""
URL configuration for portfolio_backend project.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from portfolio.views import (
    SiteSettingsViewSet, SkillViewSet, HeroViewSet, AboutViewSet,
    ProjectViewSet, ExperienceViewSet, EducationViewSet, AchievementViewSet,
    BlogPostViewSet, ServiceViewSet, CaseStudyViewSet, ContactInfoViewSet, CourseViewSet
)

router = DefaultRouter()
router.register(r'site-settings', SiteSettingsViewSet, basename='site-settings')
router.register(r'skills', SkillViewSet, basename='skills')
router.register(r'hero', HeroViewSet, basename='hero')
router.register(r'about', AboutViewSet, basename='about')
router.register(r'projects', ProjectViewSet, basename='projects')
router.register(r'experience', ExperienceViewSet, basename='experience')
router.register(r'education', EducationViewSet, basename='education')
router.register(r'achievements', AchievementViewSet, basename='achievements')
router.register(r'blog', BlogPostViewSet, basename='blog')
router.register(r'courses', CourseViewSet, basename='courses')
router.register(r'services', ServiceViewSet, basename='services')
router.register(r'case-studies', CaseStudyViewSet, basename='case-studies')
router.register(r'contact', ContactInfoViewSet, basename='contact')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
# Add media URL serving for development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)