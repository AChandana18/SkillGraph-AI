"""
Career recommendation, job matching, and skill gap analysis services.
"""
from django.contrib.auth.models import User

from resumes.models import ExtractedSkill

from .models import CareerRecommendation, CareerRole, CareerSkill, SkillGapReport


def get_user_skills(user):
    """Return set of skill names extracted from user's resume."""
    return set(
        ExtractedSkill.objects.filter(user=user).values_list('skill_name', flat=True)
    )


def calculate_match(user_skills, required_skills):
    """
    Calculate career match percentage.
    Formula: (Matching Skills / Total Required Skills) * 100
    """
    if not required_skills:
        return 0.0, [], list(required_skills)

    required_set = set(required_skills)
    matched = sorted(user_skills & required_set)
    missing = sorted(required_set - user_skills)
    percentage = round((len(matched) / len(required_set)) * 100, 1)
    return percentage, matched, missing


def generate_career_recommendations(user):
    """Generate top 3 career recommendations for a user."""
    user_skills = get_user_skills(user)
    CareerRecommendation.objects.filter(user=user).delete()

    results = []
    for career in CareerRole.objects.all():
        required = career.get_required_skills()
        percentage, matched, missing = calculate_match(user_skills, required)
        results.append({
            'career': career,
            'percentage': percentage,
            'matched': matched,
            'missing': missing,
        })

    results.sort(key=lambda x: x['percentage'], reverse=True)
    top_3 = results[:3]

    for rank, item in enumerate(top_3, start=1):
        CareerRecommendation.objects.create(
            user=user,
            career_role=item['career'],
            match_percentage=item['percentage'],
            matched_skills=', '.join(item['matched']),
            missing_skills=', '.join(item['missing']),
            rank=rank,
        )

    return top_3


def get_job_match(user, career_role):
    """
    Calculate job match score for selected career.
    Formula: (Matching Skills / Total Required Skills) * 100
    """
    user_skills = get_user_skills(user)
    required = career_role.get_required_skills()
    percentage, matched, missing = calculate_match(user_skills, required)
    return {
        'match_score': percentage,
        'matched_skills': matched,
        'missing_skills': missing,
        'required_skills': required,
        'current_skills': sorted(user_skills),
    }


def analyze_skill_gap(user, career_role):
    """Generate skill gap analysis with priority levels."""
    job_match = get_job_match(user, career_role)
    missing = job_match['missing_skills']

    high_priority = []
    medium_priority = []
    low_priority = []

    career_skills = CareerSkill.objects.filter(career_role=career_role)
    skill_priority_map = {cs.skill_name: cs.priority_level for cs in career_skills}

    for skill in missing:
        priority = skill_priority_map.get(skill, 'medium')
        if priority == 'high':
            high_priority.append(skill)
        elif priority == 'low':
            low_priority.append(skill)
        else:
            medium_priority.append(skill)

    report, _ = SkillGapReport.objects.update_or_create(
        user=user,
        career_role=career_role,
        defaults={
            'current_skills': ', '.join(job_match['current_skills']),
            'required_skills': ', '.join(job_match['required_skills']),
            'missing_skills': ', '.join(missing),
            'high_priority': ', '.join(high_priority),
            'medium_priority': ', '.join(medium_priority),
            'low_priority': ', '.join(low_priority),
            'job_match_score': job_match['match_score'],
        },
    )

    return {
        'report': report,
        'current_skills': job_match['current_skills'],
        'required_skills': job_match['required_skills'],
        'missing_skills': missing,
        'high_priority': high_priority,
        'medium_priority': medium_priority,
        'low_priority': low_priority,
        'job_match_score': job_match['match_score'],
        'matched_skills': job_match['matched_skills'],
    }


def select_career(user, career_role):
    """User selects a career for further analysis."""
    from accounts.models import UserProfile
    from roadmap.services import generate_roadmap
    from tracker.services import initialize_learning_progress

    profile, _ = UserProfile.objects.get_or_create(user=user)
    profile.selected_career = career_role
    profile.save()

    gap_analysis = analyze_skill_gap(user, career_role)
    generate_roadmap(user, career_role)
    initialize_learning_progress(user, career_role)

    return gap_analysis
