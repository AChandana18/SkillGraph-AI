from django.contrib import admin

from .models import RoadmapStage


@admin.register(RoadmapStage)
class RoadmapStageAdmin(admin.ModelAdmin):
    list_display = ('career_role', 'stage_number', 'skill', 'duration')
    list_filter = ('career_role',)
