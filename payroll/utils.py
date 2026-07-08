from attendance.models import Attendance

def calculate_deductions(employee, month, year, basic_salary):
    total_days = 30
    absent_days = Attendance.objects.filter(
        employee=employee,
        date__month=month,
        date__year=year,
        status='Absent'
    ).count()

    per_day_salary = basic_salary / total_days
    return per_day_salary * absent_days
