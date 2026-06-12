"""
Learning progress tracking, topic progress, and dynamic roadmap updates.
"""
from django.contrib.auth.models import User
from django.utils import timezone

from careers.models import CareerRole
from roadmap.models import RoadmapStage

from .models import LearningProgress, LearningResource, LearningTopic, TopicProgress


def initialize_learning_progress(user, career_role):
    """Create learning progress entries for all roadmap stages."""
    stages = RoadmapStage.objects.filter(career_role=career_role)
    for stage in stages:
        LearningProgress.objects.get_or_create(
            user=user,
            roadmap_stage=stage,
            defaults={'status': 'not_started'},
        )


def update_progress(user, progress_id, new_status):
    """Update learning progress status for a roadmap stage."""
    progress = LearningProgress.objects.get(pk=progress_id, user=user)
    progress.status = new_status
    progress.save()

    # Sync topic completions with the status change
    skill_name = progress.roadmap_stage.skill
    topics = LearningTopic.objects.filter(skill_name__iexact=skill_name)

    if new_status == 'completed':
        # Mark all topics complete
        for topic in topics:
            tp, _ = TopicProgress.objects.get_or_create(user=user, learning_topic=topic)
            if not tp.is_completed:
                tp.mark_complete()
    elif new_status == 'not_started':
        # Uncheck all topics
        TopicProgress.objects.filter(
            user=user, learning_topic__in=topics
        ).update(is_completed=False, completed_at=None)

    return progress


def sync_progress_status_from_topics(user, progress):
    """
    Auto-transition LearningProgress status from topic completion counts.
    Returns a congratulations message when the skill is fully completed.
    """
    skill_name = progress.roadmap_stage.skill
    _, _, topic_total, percentage = get_skill_topic_progress(user, skill_name)

    if percentage == 100 and topic_total > 0:
        if progress.status != 'completed':
            progress.status = 'completed'
            progress.save()
        return f'Congratulations! You have completed {skill_name}.'

    if percentage > 0:
        if progress.status != 'in_progress':
            progress.status = 'in_progress'
            progress.save()
        return None

    if progress.status != 'not_started':
        progress.status = 'not_started'
        progress.save()
    return None


def build_skill_progress_response(user, progress, congrats_message=None):
    """Build JSON payload for AJAX topic toggle responses."""
    skill_name = progress.roadmap_stage.skill
    _, done_count, topic_total, percentage = get_skill_topic_progress(user, skill_name)
    summary = get_progress_summary(user)

    filled_s = int(round(percentage / 10))
    skill_progress_bar = '█' * filled_s + '░' * (10 - filled_s) + f' {percentage}%'

    progress.refresh_from_db()

    return {
        'success': True,
        'topics_done': done_count,
        'topics_total': topic_total,
        'topic_percentage': percentage,
        'skill_progress_bar': skill_progress_bar,
        'status': progress.status,
        'status_display': progress.get_status_display(),
        'congrats_message': congrats_message,
        'completion_percentage': summary['completion_percentage'],
        'text_progress_bar': summary['text_progress_bar'],
        'completed_count': summary['completed_count'],
        'remaining_count': len(summary['remaining_skills']),
    }


def get_skill_topic_progress(user, skill_name):
    """
    Returns (topics_with_status, completed_count, total_count, percentage)
    for a given skill name and user.
    """
    topics = LearningTopic.objects.filter(skill_name__iexact=skill_name).order_by('display_order')
    total = topics.count()
    if total == 0:
        return [], 0, 0, 0

    done_ids = set(
        TopicProgress.objects.filter(
            user=user, learning_topic__in=topics, is_completed=True
        ).values_list('learning_topic_id', flat=True)
    )

    topics_with_status = []
    for t in topics:
        topics_with_status.append({
            'topic': t,
            'is_completed': t.pk in done_ids,
        })

    completed = len(done_ids)
    percentage = int(round((completed / total) * 100))
    return topics_with_status, completed, total, percentage


def get_progress_summary(user):
    """
    Calculate roadmap completion, topic-level progress, and next recommended skill.
    Returns comprehensive learning data.
    """
    profile = user.profile
    if not profile.selected_career:
        return None

    progress_items = LearningProgress.objects.filter(
        user=user,
        roadmap_stage__career_role=profile.selected_career,
    ).select_related('roadmap_stage').order_by('roadmap_stage__stage_number')

    if not progress_items.exists():
        initialize_learning_progress(user, profile.selected_career)
        progress_items = LearningProgress.objects.filter(
            user=user,
            roadmap_stage__career_role=profile.selected_career,
        ).select_related('roadmap_stage').order_by('roadmap_stage__stage_number')

    total = progress_items.count()
    completed = progress_items.filter(status='completed').count()
    in_progress_qs = progress_items.filter(status='in_progress')
    not_started_qs = progress_items.filter(status='not_started')

    completion_percentage = int(round((completed / total) * 100)) if total > 0 else 0

    # Text progress bar: ████░░░░░░ 40%
    filled = int(round(completion_percentage / 10))
    text_progress_bar = '█' * filled + '░' * (10 - filled) + f' {completion_percentage}%'

    completed_skills = [p.roadmap_stage.skill for p in progress_items if p.status == 'completed']
    remaining_skills = [p.roadmap_stage.skill for p in progress_items if p.status != 'completed']

    # Next recommended skill: first non-completed
    next_skill = None
    for p in progress_items:
        if p.status != 'completed':
            next_skill = p.roadmap_stage.skill
            break

    # Currently learning skill and its progress %
    currently_learning = None
    current_skill_progress = 0
    for p in progress_items:
        if p.status == 'in_progress':
            currently_learning = p.roadmap_stage.skill
            _, _, _, current_skill_progress = get_skill_topic_progress(user, currently_learning)
            break

    # Latest completed skill
    latest_completed = progress_items.filter(status='completed').order_by('-updated_at').first()
    latest_completed_skill = latest_completed.roadmap_stage.skill if latest_completed else None

    # Fetch learning resources (keyed by lowercase skill name)
    resources = {r.skill_name.lower(): r for r in LearningResource.objects.all()}

    # Attach resources + topics to each progress item
    for p in progress_items:
        skill_lower = p.roadmap_stage.skill.lower()
        p.learning_resource = resources.get(skill_lower)
        topics_with_status, done_count, topic_total, pct = get_skill_topic_progress(
            user, p.roadmap_stage.skill
        )
        p.topics_list = topics_with_status
        p.topics_done = done_count
        p.topics_total = topic_total
        p.topic_percentage = pct
        # Skill-level text progress bar
        filled_s = int(round(pct / 10))
        p.skill_progress_bar = '█' * filled_s + '░' * (10 - filled_s) + f' {pct}%'

    return {
        'progress_items': progress_items,
        'completion_percentage': completion_percentage,
        'text_progress_bar': text_progress_bar,
        'completed_skills': completed_skills,
        'remaining_skills': remaining_skills,
        'next_skill': next_skill,
        'currently_learning': currently_learning,
        'current_skill_progress': current_skill_progress,
        'latest_completed_skill': latest_completed_skill,
        'total_stages': total,
        'completed_count': completed,
        'in_progress_count': in_progress_qs.count(),
        'not_started_count': not_started_qs.count(),
        'all_completed': (completed == total) and total > 0,
    }
