from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Employee
from .forms import EmployeeForm, BurnoutAssessmentForm


@login_required
def dashboard(request):
    total_employees = Employee.objects.count()
    active_employees = Employee.objects.filter(is_active=True).count()
    departments = Employee.objects.values('department').distinct().count()
    
    context = {
        'total_employees': total_employees,
        'active_employees': active_employees,
        'departments': departments
    }
    return render(request, 'employees/dashboard.html', context)


# Employee CRUD
@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees/employee_list.html', {'employees': employees})


@login_required
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee added successfully!")
            return redirect('employees:employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Add Employee'})


@login_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee updated successfully!")
            return redirect('employees:employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Edit Employee'})


@login_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        messages.success(request, "Employee deleted successfully!")
        return redirect('employees:employee_list')
    return render(request, 'employees/employee_confirm_delete.html', {'employee': employee})


@login_required
def home(request):
    return render(request, 'employees/home.html')


@login_required
def services(request):
    return render(request, 'employees/services.html')


@login_required
def contact(request):
    return render(request, 'employees/contact.html')


@login_required
def burnout_form(request):
    form = BurnoutAssessmentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('burnout_dashboard')

    return render(request, 'burnout/form.html', {'form': form})



