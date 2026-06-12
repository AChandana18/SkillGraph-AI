from django.db import models


class RoadmapStage(models.Model):
    career_role = models.ForeignKey('careers.CareerRole', on_delete=models.CASCADE, related_name='roadmap_stages')
    stage_number = models.PositiveIntegerField()
    skill = models.CharField(max_length=100)
    project = models.CharField(max_length=300)
    certification = models.CharField(max_length=300)
    duration = models.CharField(max_length=50)

    class Meta:
        ordering = ['career_role', 'stage_number']
        unique_together = ('career_role', 'stage_number')

    def __str__(self):
        return f"{self.career_role.role_name} - Stage {self.stage_number}: {self.skill}"
