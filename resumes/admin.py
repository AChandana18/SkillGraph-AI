from django.contrib import admin

from .models import ExtractedSkill, Resume


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('user', 'candidate_name', 'filename', 'uploaded_at', 'is_active')
    list_filter = ('uploaded_at', 'is_active')
    search_fields = ('user__username', 'candidate_name', 'email')


@admin.register(ExtractedSkill)
class ExtractedSkillAdmin(admin.ModelAdmin):
    list_display = ('user', 'skill_name', 'resume')
    search_fields = ('user__username', 'skill_name')
