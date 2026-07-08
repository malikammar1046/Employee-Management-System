from django.shortcuts import render, redirect
from .forms import AttendanceForm
from .models import Attendance
from django.contrib.auth.decorators import login_required

@login_required
def attendance_list(request):
    records = Attendance.objects.all().order_by('-date')
    return render(request, 'attendance/attendance_list.html', {'records': records})
@login_required
def attendance_add(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'attendance/attendance_form.html', {'form': form})
