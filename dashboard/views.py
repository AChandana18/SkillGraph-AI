import json

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from careers.models import CareerRecommendation, SkillGapReport
from careers.services import get_job_match
from resumes.models import ExtractedSkill, Resume
from roadmap.services import get_roadmap_for_user
from tracker.services import get_progress_summary


@login_required
def home_view(request):
    user = request.user
    profile = user.profile

    resume = Resume.objects.filter(user=user, is_active=True).first()
    skills = list(ExtractedSkill.objects.filter(user=user).values_list('skill_name', flat=True))
    recommendations = CareerRecommendation.objects.filter(user=user).select_related('career_role')[:3]

    selected_career = profile.selected_career
    job_match = None
    gap_report = None
    gap_priorities = None

    if selected_career:
        job_match = get_job_match(user, selected_career)
        gap_report = SkillGapReport.objects.filter(
            user=user, career_role=selected_career
        ).first()
        if gap_report:
            gap_priorities = {
                'high': gap_report.get_high_priority_list(),
                'medium': gap_report.get_medium_priority_list(),
                'low': gap_report.get_low_priority_list(),
            }

    progress_summary = get_progress_summary(user) if selected_career else None
    roadmap = get_roadmap_for_user(user) if selected_career else []
    roadmap_stages = [item['stage'] for item in roadmap] if roadmap else []

    career_labels = [r.career_role.role_name for r in recommendations]
    career_scores = [r.match_percentage for r in recommendations]

    progress_labels = []
    progress_data = []
    if progress_summary:
        status_map = {'completed': 100, 'in_progress': 50, 'not_started': 0}
        for item in progress_summary['progress_items']:
            progress_labels.append(item.roadmap_stage.skill)
            progress_data.append(status_map.get(item.status, 0))

    skill_distribution = {'matched': 0, 'missing': 0}
    if job_match:
        skill_distribution['matched'] = len(job_match['matched_skills'])
        skill_distribution['missing'] = len(job_match['missing_skills'])

    completed_skills_count = progress_summary['completed_count'] if progress_summary else 0
    remaining_skills_count = len(progress_summary['remaining_skills']) if progress_summary else 0
    learning_progress_percent = progress_summary['completion_percentage'] if progress_summary else 0
    currently_learning = progress_summary['currently_learning'] if progress_summary else None
    current_skill_progress = progress_summary['current_skill_progress'] if progress_summary else 0
    latest_completed_skill = progress_summary['latest_completed_skill'] if progress_summary else None

    chart_data = json.dumps({
        'career_labels': career_labels,
        'career_scores': career_scores,
        'progress_labels': progress_labels,
        'progress_data': progress_data,
        'skill_distribution': skill_distribution,
        'completed_skills_count': completed_skills_count,
        'remaining_skills_count': remaining_skills_count,
        'learning_progress_percent': learning_progress_percent,
        'current_skill_progress': current_skill_progress,
    })

    return render(request, 'dashboard/home.html', {
        'profile': profile,
        'resume': resume,
        'skills': skills,
        'recommendations': recommendations,
        'selected_career': selected_career,
        'job_match': job_match,
        'gap_report': gap_report,
        'gap_priorities': gap_priorities,
        'progress_summary': progress_summary,
        'roadmap': roadmap,
        'roadmap_stages': roadmap_stages,
        'chart_data': chart_data,
        'currently_learning': currently_learning,
        'current_skill_progress': current_skill_progress,
        'latest_completed_skill': latest_completed_skill,
    })


def landing_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard')
    return render(request, 'dashboard/landing.html')
