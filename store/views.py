from django.shortcuts import redirect, render
from django.http import HttpResponse
from .forms import StudentModelForm
from .forms import AddEmployeeForm
from .forms import StudentForm
from .models import Employee
import pdb

def student_form_view(request):
    return HttpResponse("This is Student Form Page")


def about_us(request):
    return HttpResponse("This is About Us Page")


def index(request):
    student = StudentForm()
    return render(request, 'store/index.html', {'student': student})

def student_model_form_view(request):
    student = StudentModelForm()
    return render(request, 'store/studentmodelform.html', {'student': student})

def add_employee(request):
    if request.method == "POST":
        form = AddEmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('store_home')
    else:
        form = AddEmployeeForm()

    return render(request, 'store/employee_form.html', {'form': form})

def store_home(request):
    return render(request, 'store/store_home.html')