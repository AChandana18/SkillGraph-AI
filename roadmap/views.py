from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.contrib import messages

from .services import get_roadmap_for_user


@login_required
def roadmap_view(request):
    profile = request.user.profile
    if not profile.selected_career:
        messages.warning(request, 'Please select a career first to view your roadmap.')
        return redirect('careers:recommendations')

    roadmap = get_roadmap_for_user(request.user)
    stages = [item['stage'] for item in roadmap]

    return render(request, 'roadmap/roadmap.html', {
        'career': profile.selected_career,
        'stages': stages,
        'roadmap_data': roadmap,
    })
