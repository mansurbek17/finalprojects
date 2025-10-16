from django.db import models
from .auth_users import *
from .model_teacher import *
from .model_student import *
from .model_group import *

# Kurslar uchun model





class Course(BaseModel):
    title = models.CharField(max_length=150)
    descriptions = models.TextField(max_length=500 , null=True, blank=True)

    def __str__(self):
        return self.title
    

# Xodimlarning darajasini  belgilash uchun model

class Department(BaseModel):
    title = models.CharField(max_length=150)
    is_active = models.BooleanField(default=True)
    descriptions = models.TextField(max_length=500 , null=True, blank=True)

    def __str__(self):
        return self.title
    

#Xodimlar datalarini saqlash uchun yuqoridagi Course va Department modellariga ForeignKey orqali bog'lab qo'yamiz

class Teacher(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE ,related_name='user')
    username = models.CharField(max_length=150)
    address = models.CharField(max_length=250)
    phone = models.CharField(max_length=20)
    departments = models.ForeignKey(Department,on_delete=models.CASCADE,  related_name='get_department')
    course = models.ManyToManyField(Course, related_name='get_course')
    descriptions = models.CharField(max_length=500 , null=True, blank=True)


    def __str__(self):
        return self.phone
