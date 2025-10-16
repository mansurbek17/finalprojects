from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from app.models.model_student import *
from drf_yasg.utils import swagger_auto_schema
from app.serializers.serializer_attendance import *
from app.models.auth_users import *
from app.serializers.serializers_student import *
from app.serializers.serializers_group import *
from app.models.model_group import *
from django.db.models.functions import TruncMonth, TruncYear
from django.db.models import Count



@permission_classes([AllowAny])
class MockTwoMonth(APIView):

    def get(self, request, date1, date2):

        date1 = request.query_params.get('date1', date1)
        date2 = request.query_params.get('date2', date2)

        from django.utils.dateparse import parse_date

        date1_parsed = parse_date(str(date1))
        date2_parsed = parse_date(str(date2))

        if not date1_parsed or not date2_parsed:
            return Response({"error": "Invalid date format. Use YYYY-MM-DD."}, status=status.HTTP_400_BAD_REQUEST)
        students = Student.objects.filter(
            user__created_at__range=(date1_parsed,date2_parsed)
        )




        data = {
            "message": "mock data",
            "status": "success",
            "students": students,
            "date1": date1,
            "date2": date2,
        }
        return Response(data, status=status.HTTP_200_OK)


class MockDataView(APIView):
    permission_classes = ([AllowAny])
    
    def get(self, request, year, month):
        year = request.query_params.get('year', year)
        month = request.query_params.get('month', month)

        try:
            year = int(year)
            month = int(month)
        except ValueError:
            return Response({"error": "Invalid year or month"}, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.all()
        print(month)
        students = Student.objects.filter(user__created_at__year = year, user__created_at__month = month).values('user__created_at__year', 'user__created_at__month').annotate(total = Count('id'))
        
        data = {
            "message": "mock data",
            "status": "success",
            "year": year,
            "month": month,
            "data": students
        }
        return Response(data, status=status.HTTP_200_OK)


@permission_classes([AllowAny])
class MockDataActiveStudents(APIView):

    def get(self,request):
        students = Student.objects.all()
        groups = GroupStudent.objects.all()
        groups_students = groups.first().students_set.all()
        student_serializer = StudentSerializer(students,many=True)
        group_serializer = GroupStudentSerializer(groups,many=True)
        all_students = []
        for g in groups:
            students_in_group = g.students_set.all()
            all_students.extend(students_in_group)
            print(g.name)

        groups_data = []
        for group in groups:
            students_in_group = group.students_set.all()
            students_serializer = StudentSerializer(students_in_group, many=True)
            count = group.student_count
            groups_data.append({
            "group_name": group.name,
            "student_count": count,
            "students": students_serializer.data
            })
        group_serializer_student = StudentSerializer(all_students, many=True)

        return Response({"data":groups_data},status=status.HTTP_200_OK)
