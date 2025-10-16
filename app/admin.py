from django.contrib import admin
from .models import *
from .models.model_attendance import *
from .models.model_mock import *
from .models.model_homeword import *
admin.site.register([Day, GroupStudent, Student, Teacher, TableType, Table,  Course, User,  Attendance, AttendanceLeve1, StudentStatus, Homework, HomeworkUpload,Department,Rooms])

# Register your models here.
