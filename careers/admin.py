from django.contrib import admin

from .models import CareerRecommendation, CareerRole, CareerSkill, SkillGapReport


class CareerSkillInline(admin.TabularInline):
    model = CareerSkill
    extra = 1


@admin.register(CareerRole)
class CareerRoleAdmin(admin.ModelAdmin):
    list_display = ('role_name', 'description')
    search_fields = ('role_name',)
    inlines = [CareerSkillInline]


@admin.register(CareerSkill)
class CareerSkillAdmin(admin.ModelAdmin):
    list_display = ('career_role', 'skill_name', 'priority_level')
    list_filter = ('priority_level', 'career_role')


@admin.register(CareerRecommendation)
class CareerRecommendationAdmin(admin.ModelAdmin):
    list_display = ('user', 'career_role', 'match_percentage', 'rank')
    list_filter = ('career_role',)


@admin.register(SkillGapReport)
class SkillGapReportAdmin(admin.ModelAdmin):
    list_display = ('user', 'career_role', 'job_match_score', 'created_at')
