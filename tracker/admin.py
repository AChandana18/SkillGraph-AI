from django.contrib import admin

from .models import LearningProgress, LearningResource


@admin.register(LearningProgress)
class LearningProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'roadmap_stage', 'status', 'updated_at')
    list_filter = ('status',)


@admin.register(LearningResource)
class LearningResourceAdmin(admin.ModelAdmin):
    list_display = (
        'skill_name', 'course_name', 'practice_platform',
        'project_name', 'estimated_duration',
    )
    search_fields = ('skill_name', 'course_name')
    fieldsets = (
        (None, {'fields': ('skill_name', 'estimated_duration')}),
        ('Course', {'fields': ('course_name', 'course_link', 'youtube_link')}),
        ('Practice', {'fields': ('practice_platform', 'practice_link')}),
        ('Project', {'fields': ('project_name', 'project_description', 'project_link')}),
    )

