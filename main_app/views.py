from django.shortcuts import redirect, render
from .forms import StudentForm
from .models import Student

def homepage(request):
    return render(request, 'homepage.html')


def all_students(request):
    students = Student.objects.all()
    return render(request, 'students.html', {'students': students})


def student_details(request, id):
    student = Student.objects.get(id=id)
    return render(request, 'student_details.html', {'student': student})


def create_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/students/')
    else:
        form = StudentForm()
    return render(request, 'student_form.html', {'form': form, 'title': 'Create Student'})


def update_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('/students/')
    else:
        form = StudentForm(instance=student)
    return render(request, 'student_form.html', {'form': form, 'title': 'Update Student'})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('/students/')
    return render(request, 'student_confirm_delete.html', {'student': student})
