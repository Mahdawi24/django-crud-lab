from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from .forms import NoteForm, StudentForm
from .models import Note, Student

def homepage(request):
    return render(request, 'homepage.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('students')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


@login_required
def all_students(request):
    students = Student.objects.filter(owner=request.user)
    return render(request, 'students.html', {'students': students})


@login_required
def student_details(request, id):
    student = get_object_or_404(Student, id=id, owner=request.user)
    return render(request, 'student_details.html', {'student': student})


@login_required
def create_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.owner = request.user
            student.save()
            return redirect('students')
    else:
        form = StudentForm()
    return render(request, 'student_form.html', {'form': form, 'title': 'Create Student'})


@login_required
def update_student(request, id):
    student = get_object_or_404(Student, id=id, owner=request.user)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = StudentForm(instance=student)
    return render(request, 'student_form.html', {'form': form, 'title': 'Update Student'})


@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id, owner=request.user)
    if request.method == 'POST':
        student.delete()
        return redirect('students')
    return render(request, 'student_confirm_delete.html', {'student': student})


@login_required
def note_details(request, student_id, note_id):
    student = get_object_or_404(Student, id=student_id, owner=request.user)
    note = get_object_or_404(Note, id=note_id, student=student)
    return render(request, 'note_details.html', {'student': student, 'note': note})


@login_required
def create_note(request, student_id):
    student = get_object_or_404(Student, id=student_id, owner=request.user)
    form = NoteForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        note = form.save(commit=False)
        note.student = student
        note.save()
        return redirect('student-detail', id=student.id)
    return render(request, 'note_form.html', {'form': form, 'student': student, 'title': 'Add Note'})


@login_required
def update_note(request, student_id, note_id):
    student = get_object_or_404(Student, id=student_id, owner=request.user)
    note = get_object_or_404(Note, id=note_id, student=student)
    form = NoteForm(request.POST or None, instance=note)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student-detail', id=student.id)
    return render(request, 'note_form.html', {'form': form, 'student': student, 'title': 'Edit Note'})


@login_required
def delete_note(request, student_id, note_id):
    student = get_object_or_404(Student, id=student_id, owner=request.user)
    note = get_object_or_404(Note, id=note_id, student=student)
    if request.method == 'POST':
        note.delete()
        return redirect('student-detail', id=student.id)
    return render(request, 'note_confirm_delete.html', {'student': student, 'note': note})
