from django.db import models

from .model_student import *
from .model_teacher import *
from .model_group import *
from .auth_users import *
#yuqlama darajasi 

class AttendanceLeve1(models.Model):
    title = models.CharField(max_length=255)
    descriptions = models.CharField(max_length=255 , blank=True , null=True)

    def __str__(self):
        return self.title
    


#yuqlama

class Attendance(BaseModel):
    leve1 = models.ForeignKey(AttendanceLeve1, on_delete=models.RESTRICT)
    absent_students = models.ManyToManyField(Student,blank=True,related_name="absents")
    group = models.ForeignKey(GroupStudent, on_delete=models.RESTRICT)

    def __str__(self):
        return self.leve1   
    
