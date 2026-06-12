from django.db import models
from django.contrib.auth.models import User


class CareerRole(models.Model):
    role_name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['role_name']

    def __str__(self):
        return self.role_name

    def get_required_skills(self):
        return list(self.skills.values_list('skill_name', flat=True))


class CareerSkill(models.Model):
    PRIORITY_CHOICES = [
        ('high', 'High Priority'),
        ('medium', 'Medium Priority'),
        ('low', 'Low Priority'),
    ]

    career_role = models.ForeignKey(CareerRole, on_delete=models.CASCADE, related_name='skills')
    skill_name = models.CharField(max_length=100)
    priority_level = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')

    class Meta:
        unique_together = ('career_role', 'skill_name')
        ordering = ['priority_level', 'skill_name']

    def __str__(self):
        return f"{self.career_role.role_name} - {self.skill_name}"


class CareerRecommendation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='career_recommendations')
    career_role = models.ForeignKey(CareerRole, on_delete=models.CASCADE)
    match_percentage = models.FloatField(default=0.0)
    matched_skills = models.TextField(blank=True)
    missing_skills = models.TextField(blank=True)
    rank = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['rank']
        unique_together = ('user', 'career_role')

    def __str__(self):
        return f"{self.user.username} - {self.career_role.role_name} ({self.match_percentage}%)"

    def get_matched_skills_list(self):
        return [s.strip() for s in self.matched_skills.split(',') if s.strip()]

    def get_missing_skills_list(self):
        return [s.strip() for s in self.missing_skills.split(',') if s.strip()]


class SkillGapReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='skill_gap_reports')
    career_role = models.ForeignKey(CareerRole, on_delete=models.CASCADE)
    current_skills = models.TextField(blank=True)
    required_skills = models.TextField(blank=True)
    missing_skills = models.TextField(blank=True)
    high_priority = models.TextField(blank=True)
    medium_priority = models.TextField(blank=True)
    low_priority = models.TextField(blank=True)
    job_match_score = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.career_role.role_name} Gap Report"

    @staticmethod
    def parse_skill_list(text):
        return [s.strip() for s in (text or '').split(',') if s.strip()]

    def get_high_priority_list(self):
        return self.parse_skill_list(self.high_priority)

    def get_medium_priority_list(self):
        return self.parse_skill_list(self.medium_priority)

    def get_low_priority_list(self):
        return self.parse_skill_list(self.low_priority)

    def get_current_skills_list(self):
        return self.parse_skill_list(self.current_skills)

    def get_required_skills_list(self):
        return self.parse_skill_list(self.required_skills)

    def get_missing_skills_list(self):
        return self.parse_skill_list(self.missing_skills)
