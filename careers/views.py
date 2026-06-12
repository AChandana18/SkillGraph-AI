from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages

from .models import CareerRecommendation, CareerRole, SkillGapReport
from .services import analyze_skill_gap, generate_career_recommendations, get_job_match, select_career


@login_required
def recommendations_view(request):
    recs = CareerRecommendation.objects.filter(user=request.user)
    if not recs.exists():
        generate_career_recommendations(request.user)
        recs = CareerRecommendation.objects.filter(user=request.user)

    return render(request, 'careers/recommendations.html', {
        'recommendations': recs,
    })


@login_required
def select_career_view(request, pk):
    career = get_object_or_404(CareerRole, pk=pk)
    gap = select_career(request.user, career)
    messages.success(
        request,
        f'You selected {career.role_name}. Job match score: {gap["job_match_score"]}%',
    )
    return redirect('careers:job_match')


@login_required
def job_match_view(request):
    profile = request.user.profile
    if not profile.selected_career:
        messages.warning(request, 'Please select a career first.')
        return redirect('careers:recommendations')

    career = profile.selected_career
    match_data = get_job_match(request.user, career)
    return render(request, 'careers/job_match.html', {
        'career': career,
        'match_data': match_data,
    })


@login_required
def skill_gap_view(request):
    profile = request.user.profile
    if not profile.selected_career:
        messages.warning(request, 'Please select a career first.')
        return redirect('careers:recommendations')

    career = profile.selected_career
    gap = analyze_skill_gap(request.user, career)
    return render(request, 'careers/skill_gap.html', {
        'career': career,
        'gap': gap,
    })


@login_required
def skill_gap_report_pdf(request):
    """Generate PDF skill gap report using ReportLab."""
    from io import BytesIO
    from django.http import HttpResponse
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    profile = request.user.profile
    if not profile.selected_career:
        messages.warning(request, 'Please select a career first.')
        return redirect('careers:recommendations')

    career = profile.selected_career
    gap = analyze_skill_gap(request.user, career)

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph('SkillGraph AI - Skill Gap Report', styles['Title']))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(f'Student: {request.user.get_full_name() or request.user.username}', styles['Normal']))
    elements.append(Paragraph(f'Selected Career: {career.role_name}', styles['Normal']))
    elements.append(Paragraph(f'Job Match Score: {gap["job_match_score"]}%', styles['Normal']))
    elements.append(Spacer(1, 20))

    data = [
        ['Category', 'Skills'],
        ['Current Skills', ', '.join(gap['current_skills']) or 'None'],
        ['Required Skills', ', '.join(gap['required_skills'])],
        ['Missing Skills', ', '.join(gap['missing_skills']) or 'None'],
        ['High Priority', ', '.join(gap['high_priority']) or 'None'],
        ['Medium Priority', ', '.join(gap['medium_priority']) or 'None'],
        ['Low Priority', ', '.join(gap['low_priority']) or 'None'],
    ]
    table = Table(data, colWidths=[120, 400])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4e73df')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    elements.append(table)

    doc.build(elements)
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="skill_gap_report_{career.role_name}.pdf"'
    return response
