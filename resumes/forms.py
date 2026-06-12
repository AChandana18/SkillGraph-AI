from django import forms
from django.core.validators import FileExtensionValidator

from .models import Resume


class ResumeUploadForm(forms.ModelForm):
    resume_file = forms.FileField(
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'docx'])],
        help_text='Upload PDF or DOCX file (max 5MB)',
    )

    class Meta:
        model = Resume
        fields = ('resume_file',)

    def clean_resume_file(self):
        file = self.cleaned_data.get('resume_file')
        if file and file.size > 5 * 1024 * 1024:
            raise forms.ValidationError('File size must be under 5MB.')
        return file

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['resume_file'].widget = forms.FileInput(
            attrs={'class': 'form-control', 'accept': '.pdf,.docx'}
        )
