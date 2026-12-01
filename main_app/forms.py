from django import forms
from .models import Note, Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'is_enrolled']


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'body']
