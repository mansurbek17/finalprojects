from django.db import models
from app.models import *
from app.models.model_student import Student
from app.models.model_group import *

class StudentStatus(models.Model):
    STATUS_CHOICES = [
        ("active", "O'qishni davom ettirmoqda"),
        ("finished", "Bitirgan"),
        ("dropped", "O'qishni tashlab ketgan"),
        ("paused", "Vaqtincha to'xtatgan"),
    ]

    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="status")
    group = models.ForeignKey(GroupStudent, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")
    join_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(blank=True, null=True)
    progress = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)  # 0–100%

    def __str__(self):
        return f"{self.student.full_name} - {self.get_status_display()}"