from django.shortcuts import render, redirect
from .models import Student, Attendance

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST['name'],
            roll=request.POST['roll'],
            department=request.POST['department'],
            email=request.POST['email'],
            phone=request.POST['phone']
        )
        return redirect('students')

    return render(request, 'add_students.html')


def all_students(request):
    students = Student.objects.all()
    return render(request, "all_student.html", {"students": students})


def delete_student(request, id):
    Student.objects.get(id=id).delete()
    return redirect('students')
