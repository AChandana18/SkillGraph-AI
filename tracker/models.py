from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class LearningProgress(models.Model):
    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='learning_progress')
    roadmap_stage = models.ForeignKey('roadmap.RoadmapStage', on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'roadmap_stage')
        ordering = ['roadmap_stage__stage_number']

    def __str__(self):
        return f"{self.user.username} - {self.roadmap_stage.skill}: {self.status}"

    @property
    def status_display(self):
        return dict(self.STATUS_CHOICES).get(self.status, self.status)


class LearningResource(models.Model):
    skill_name = models.CharField(max_length=100, unique=True)
    course_name = models.CharField(max_length=200)
    course_link = models.URLField(max_length=500, blank=True, default='')
    youtube_link = models.URLField(max_length=500, blank=True, null=True)
    practice_platform = models.CharField(max_length=200)
    practice_link = models.URLField(max_length=500, blank=True, default='')
    project_name = models.CharField(max_length=200)
    project_description = models.TextField(blank=True, default='')
    project_link = models.URLField(max_length=500, blank=True, default='')
    estimated_duration = models.CharField(max_length=100)

    def __str__(self):
        return self.skill_name


class LearningTopic(models.Model):
    """Stores individual learning sub-topics for a skill."""
    skill_name = models.CharField(max_length=100, db_index=True)
    topic_name = models.CharField(max_length=200)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['skill_name', 'display_order']
        unique_together = ('skill_name', 'topic_name')

    def __str__(self):
        return f"{self.skill_name} — {self.topic_name}"


class TopicProgress(models.Model):
    """Tracks per-user completion of each LearningTopic."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='topic_progress')
    learning_topic = models.ForeignKey(LearningTopic, on_delete=models.CASCADE, related_name='student_progress')
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('user', 'learning_topic')

    def __str__(self):
        status = 'done' if self.is_completed else 'pending'
        return f"{self.user.username} — {self.learning_topic.topic_name} [{status}]"

    def mark_complete(self):
        self.is_completed = True
        self.completed_at = timezone.now()
        self.save()

    def mark_incomplete(self):
        self.is_completed = False
        self.completed_at = None
        self.save()
