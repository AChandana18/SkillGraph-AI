from django.db import models
from django.contrib.auth.models import User


class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='resumes')
    resume_file = models.FileField(upload_to='resumes/%Y/%m/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    # Parsed personal details
    candidate_name = models.CharField(max_length=200, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    # Academic details
    degree = models.CharField(max_length=200, blank=True)
    college = models.CharField(max_length=200, blank=True)
    graduation_year = models.CharField(max_length=10, blank=True)
    # Professional details (JSON-like text fields)
    certifications = models.TextField(blank=True)
    projects = models.TextField(blank=True)
    internships = models.TextField(blank=True)
    raw_text = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.user.username} - {self.resume_file.name}"

    @property
    def filename(self):
        import os
        return os.path.basename(self.resume_file.name)


class ExtractedSkill(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='extracted_skills')
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='skills', null=True)
    skill_name = models.CharField(max_length=100)

    class Meta:
        unique_together = ('user', 'skill_name')
        ordering = ['skill_name']

    def __str__(self):
        return f"{self.user.username} - {self.skill_name}"
