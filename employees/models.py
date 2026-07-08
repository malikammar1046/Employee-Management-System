from django.contrib.auth.models import User
from django.db import models

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=50)
    designation = models.CharField(max_length=50)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    date_joined = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class BurnoutAssessment(models.Model):
    employee = models.ForeignKey('Employee', on_delete=models.CASCADE)

    avg_work_hours = models.PositiveIntegerField()
    overtime_days = models.PositiveIntegerField()
    stress_level = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)])
    sleep_hours = models.FloatField()
    job_satisfaction = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)])
    performance_drop = models.BooleanField()

    burnout_label = models.BooleanField(
        null=True,
        blank=True,
        help_text="Only used for ML training"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.name} - Burnout Assessment"

