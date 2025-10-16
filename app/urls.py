from django.urls import path, include
from rest_framework.routers import DefaultRouter
from app.views import  *
from app.views.view_homework import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView, TokenVerifyView,
)

from django.contrib import admin
from app.views.view_student import *
from app.views.view_group import *
from app.views.view_news import *
from app.views.view_attendance import *
from app.views.view_about import *
# from imtihon.views.staff_views import *
from rest_framework import viewsets

router = DefaultRouter()
router.register(r'days', DayViewSet)
router.register(r'rooms', RoomsViewSet)
router.register(r'table-types', TableTypeViewSet)
router.register(r'tables', TableViewSet)
router.register(r'group', GroupViewSet)
router.register(r'teacher', TeacherApi)
router.register(r'course', CourseApi)
router.register(r'department', DepartmentApi)

urlpatterns = [
    path('', include(router.urls)),

    #login
    path('login/', Login.as_view(), name='login'),
    path('admin-created/', AdminCreateStudent.as_view(), name='admin'),
    path('change-password/', ChangePassword.as_view(), name='change_password'),
    path('api/token/', Login.as_view(), name='token_obtain_pair'),
    path('send-otp/', SendOTPView.as_view(), name='send-otp'),
    path('verify-otp/', VerifyOTP.as_view(), name='verify-otp'),

    # homework
    path('api/homework_get/',HomeworkView.as_view(), name='api_homework'),
    path('api/homework/<int:pk>/',HomeworkDetailView.as_view(), name='api_homework_detail'),
    path('api/homework_put_mark/<int:pk>/',HomeworkPutMarkView.as_view(), name='api_homework_detail'),
    path('api/homework_upload/',HomeworkUploadView.as_view(), name='api_homework_detail'),


    # attendence
    path('attendance/', AttendanceView.as_view(), name='attendance'), 
    path('attendance-level/', AttendanceLevelView.as_view(), name='attendance-level'),

    # mock data
    path('mock_data/<int:year>/<int:month>/',MockDataView.as_view(),name='mock_data'),
    path('mock_data/active_students/',MockDataActiveStudents.as_view(),name='mock_data_active_students'),
    path('mock_1/<str:date1>/<str:date2>/',MockTwoMonth.as_view(),name='mock_data_two_months'),

    # #teacher
    # path('teacher/', TeacherApi.as_view(), name='teacher'),
    # path('teacher/<int:pk>/', TeacherApi.as_view(), name='teacher'),


    # student
    path('student/', StudentApi.as_view(), name='student'),
    # path("students/date-range/", StudentMonthMock.as_view(), name="student-date-range"),

    # group
    path('group/', GroupStudentApi.as_view(), name='group'),
    path('group/<int:pk>/', GroupStudentApi.as_view(), name='group'),

    # # news
    # path('news/', NewsApi.as_view(), name='news'),
    # path('news/<int:pk>/', NewsApiView.as_view(), name='news'),



    # # about
    # path('about/', AboutApi.as_view(), name='about'),
    # path('serves/', ServesApi.as_view(), name='serves'),



    path('test/', TestApi.as_view() , name='test'),

    #token
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
]