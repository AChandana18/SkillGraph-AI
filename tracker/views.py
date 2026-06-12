from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import LearningProgress, LearningTopic, TopicProgress
from .services import (
    build_skill_progress_response,
    get_progress_summary,
    get_skill_topic_progress,
    sync_progress_status_from_topics,
    update_progress,
)


@login_required
def tracker_view(request):
    profile = request.user.profile
    if not profile.selected_career:
        messages.warning(request, 'Please select a career first.')
        return redirect('careers:recommendations')

    summary = get_progress_summary(request.user)
    return render(request, 'tracker/tracker.html', {
        'summary': summary,
        'career': profile.selected_career,
    })


@login_required
@require_POST
def update_status(request, pk):
    """Handle the status dropdown update and sync topic completions."""
    progress = get_object_or_404(LearningProgress, pk=pk, user=request.user)
    new_status = request.POST.get('status')
    valid_statuses = [s[0] for s in LearningProgress.STATUS_CHOICES]
    if new_status in valid_statuses:
        update_progress(request.user, pk, new_status)
        messages.success(request, 'Learning progress updated successfully.')
    return redirect('tracker:view')


@login_required
@require_POST
def update_topics(request, progress_pk):
    """
    Toggle individual topic completions for a skill (form POST fallback).
    Auto-transitions the LearningProgress status based on topic completion.
    """
    progress = get_object_or_404(LearningProgress, pk=progress_pk, user=request.user)
    skill_name = progress.roadmap_stage.skill

    all_topics = LearningTopic.objects.filter(skill_name__iexact=skill_name)
    if not all_topics.exists():
        messages.info(request, f'No topics found for {skill_name}.')
        return redirect('tracker:view')

    checked_ids = set(
        int(v) for v in request.POST.getlist('topics') if v.isdigit()
    )

    for topic in all_topics:
        tp, _ = TopicProgress.objects.get_or_create(user=request.user, learning_topic=topic)
        if topic.pk in checked_ids:
            if not tp.is_completed:
                tp.mark_complete()
        else:
            if tp.is_completed:
                tp.mark_incomplete()

    congrats_message = sync_progress_status_from_topics(request.user, progress)

    if congrats_message:
        messages.success(request, congrats_message)
    else:
        _, done_count, topic_total, percentage = get_skill_topic_progress(request.user, skill_name)
        if percentage > 0:
            messages.success(
                request,
                f'Progress updated: {done_count}/{topic_total} topics completed ({percentage}%).',
            )
        else:
            messages.info(request, 'All topics unchecked. Status reset to Not Started.')

    return redirect('tracker:view')


@login_required
@require_POST
def toggle_topic(request, progress_pk):
    """
    AJAX endpoint: toggle a single topic checkbox and return updated progress JSON.
    """
    progress = get_object_or_404(LearningProgress, pk=progress_pk, user=request.user)
    skill_name = progress.roadmap_stage.skill

    topic_id = request.POST.get('topic_id')
    if not topic_id or not topic_id.isdigit():
        return JsonResponse({'success': False, 'error': 'Invalid topic ID.'}, status=400)

    is_checked = request.POST.get('checked', 'false').lower() == 'true'
    topic = get_object_or_404(
        LearningTopic,
        pk=int(topic_id),
        skill_name__iexact=skill_name,
    )

    tp, _ = TopicProgress.objects.get_or_create(user=request.user, learning_topic=topic)
    if is_checked:
        tp.mark_complete()
    else:
        tp.mark_incomplete()

    congrats_message = sync_progress_status_from_topics(request.user, progress)
    payload = build_skill_progress_response(request.user, progress, congrats_message)
    return JsonResponse(payload)
