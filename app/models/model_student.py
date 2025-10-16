from django.db import models
from .auth_users import *
from .model_teacher import *



class Student(BaseModel):
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    username = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    group = models.ManyToManyField('GroupStudent', related_name='get_group')
    is_line = models.BooleanField(default=False)
    descriptions = models.CharField(max_length=500 , blank=True, null=True)

    def __str__(self):
        return self.username
    


class Parents(BaseModel):
    student = models.OneToOneField(Student , on_delete=models.CASCADE , related_name= "student_parent")
    fullname = models.CharField(max_length=150 , null=True , blank=True )
    phone = models.CharField(max_length=15 ,null=True , blank= True )
    address = models.CharField(max_length=500, null=True , blank=True)


    def __str__(self):
        return self.fullname 