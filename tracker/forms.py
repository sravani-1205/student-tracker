from django import forms
from .models import Assignment, Submission

class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = '__all__'


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = [
            'student_name',
            'submitted_text'
        ]