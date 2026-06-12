from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages

from careers.services import generate_career_recommendations
from .forms import ResumeUploadForm
from .models import ExtractedSkill, Resume
from .parser import parse_resume


def save_parsed_data(resume, parsed):
    """Save parsed resume data and extracted skills to database."""
    resume.candidate_name = parsed.get('name', '')
    resume.email = parsed.get('email', '')
    resume.phone = parsed.get('phone', '')
    resume.degree = parsed.get('degree', '')
    resume.college = parsed.get('college', '')
    resume.graduation_year = parsed.get('graduation_year', '')
    resume.certifications = '\n'.join(parsed.get('certifications', []))
    resume.projects = '\n'.join(parsed.get('projects', []))
    resume.internships = '\n'.join(parsed.get('internships', []))
    resume.raw_text = parsed.get('raw_text', '')
    resume.save()

    ExtractedSkill.objects.filter(user=resume.user).delete()
    for skill in parsed.get('skills', []):
        ExtractedSkill.objects.create(
            user=resume.user,
            resume=resume,
            skill_name=skill,
        )


@login_required
def upload_resume(request):
    resumes = Resume.objects.filter(user=request.user)
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            Resume.objects.filter(user=request.user).update(is_active=False)
            resume.is_active = True
            resume.save()

            parsed = parse_resume(resume.resume_file.path)
            save_parsed_data(resume, parsed)
            generate_career_recommendations(request.user)

            profile = request.user.profile
            profile.selected_career = None
            profile.save(update_fields=['selected_career'])

            messages.success(
                request,
                f'Resume "{resume.filename}" uploaded and parsed successfully! '
                f'{len(parsed.get("skills", []))} skills extracted.',
            )
            return redirect('resumes:detail', pk=resume.pk)
    else:
        form = ResumeUploadForm()

    return render(request, 'resumes/upload.html', {
        'form': form,
        'resumes': resumes,
    })


@login_required
def resume_detail(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    skills = ExtractedSkill.objects.filter(user=request.user, resume=resume)
    return render(request, 'resumes/detail.html', {
        'resume': resume,
        'skills': skills,
        'skill_count': skills.count(),
    })


@login_required
def resume_list(request):
    from django.db.models import Count
    resumes = Resume.objects.filter(user=request.user).annotate(
        skill_count=Count('skills')
    )
    return render(request, 'resumes/list.html', {'resumes': resumes})
