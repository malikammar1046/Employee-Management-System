from django.shortcuts import render, redirect
from .forms import PayrollForm
from .models import Payroll
from .utils import calculate_deductions
from django.contrib.auth.decorators import login_required

@login_required
def payroll_list(request):
    records = Payroll.objects.all().order_by('-generated_on')
    return render(request, 'payroll/payroll_list.html', {'records': records})

@login_required
def payroll_generate(request):
    if request.method == 'POST':
        form = PayrollForm(request.POST)
        if form.is_valid():
            payroll = form.save(commit=False)

            deductions = calculate_deductions(
                payroll.employee,
                payroll.month,
                payroll.year,
                payroll.basic_salary
            )

            payroll.deductions = deductions
            payroll.net_salary = payroll.basic_salary - deductions
            payroll.save()

            return redirect('payroll_list')
    else:
        form = PayrollForm()

    return render(request, 'payroll/payroll_form.html', {'form': form})
