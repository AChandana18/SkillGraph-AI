from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    BRANCH_CHOICES = [
        ('CSE', 'Computer Science & Engineering'),
        ('IT', 'Information Technology'),
        ('ECE', 'Electronics & Communication'),
        ('EEE', 'Electrical & Electronics'),
        ('ME', 'Mechanical Engineering'),
        ('CE', 'Civil Engineering'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    branch = models.CharField(max_length=50, choices=BRANCH_CHOICES, default='CSE')
    year_of_study = models.PositiveIntegerField(default=1)
    cgpa = models.DecimalField(max_digits=4, decimal_places=2, default=0.00)
    selected_career = models.ForeignKey(
        'careers.CareerRole',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='selected_by',
    )

    def __str__(self):
        return f"{self.user.username}'s Profile"
