"""
Career roadmap generation based on prerequisites and skill gaps.
"""
from django.contrib.auth.models import User

from careers.models import CareerRole
from careers.services import get_user_skills

from .models import RoadmapStage


def generate_roadmap(user, career_role):
    """
    Generate personalized roadmap by prioritizing missing skills.
    Roadmap stages are predefined per career; user progress is tracked separately.
    """
    stages = RoadmapStage.objects.filter(career_role=career_role).order_by('stage_number')
    user_skills = get_user_skills(user)

    personalized = []
    for stage in stages:
        is_completed = stage.skill in user_skills
        personalized.append({
            'stage': stage,
            'is_skill_present': is_completed,
        })

    return personalized


def get_roadmap_for_user(user):
    """Get roadmap stages for user's selected career."""
    profile = user.profile
    if not profile.selected_career:
        return []

    career = profile.selected_career
    return generate_roadmap(user, career)
