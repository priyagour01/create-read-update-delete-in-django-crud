from django.shortcuts import render , redirect, get_object_or_404
from .models import Student

# Create your views here.
def create_student(req):
    if req.method == 'POST':
        name = req.POST.get('name')
        email = req.POST.get('email')
        age = req.POST.get('age')
        contact = req.POST.get('contact')
        course = req.POST.get('course')

        Student.objects.create(name=name, email=email, age=age, contact=contact, course=course)
        return redirect('create_student')
    
    students = Student.objects.all()
    return render(req, 'create_student.html', {'students':students})

def read(req):
    students = Student.objects.all()
    return render(req, 'read.html', {'students':students})

def update(req, id):
    stu = get_object_or_404(Student, id=id)   

    if req.method == 'POST':
        stu.name = req.POST.get('name')
        stu.email = req.POST.get('email')
        stu.age = req.POST.get('age')
        stu.contact = req.POST.get('contact')
        stu.course = req.POST.get('course')
        stu.save()
        return redirect('create_student')

    return render(req, 'update.html', {'stu': stu})

def delete(req, id):
    stu = get_object_or_404(Student, id=id)
    stu.delete()
    return redirect('create_student')