from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from ..models.model_group import *
from ..models.model_attendance import *
from ..serializers.serializers_group import *
from ..serializers.serializers_student import StudentSerializer
from ..serializers.serializer_attendance import AttendanceSerializer
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from ..models.model_group import *
from rest_framework.views import APIView
from ..serializers import *
from ..serializers.serializers_group import *
# from imtihon.permissions import TeacherPermission

class DayViewSet(viewsets.ModelViewSet):
    queryset = Day.objects.all()
    serializer_class = DaySerializer


class RoomsViewSet(viewsets.ModelViewSet):
    queryset = Rooms.objects.all()
    serializer_class = RoomsSerializer


class TableTypeViewSet(viewsets.ModelViewSet):
    queryset = TableType.objects.all()
    serializer_class = TableTypeSerializer


class TableViewSet(viewsets.ModelViewSet):
    queryset = Table.objects.all()
    serializer_class = TableSerializer


class GroupViewSet(viewsets.ModelViewSet):
    queryset = GroupStudent.objects.all()
    serializer_class = GroupStudentSerializer

class GroupStudentApi(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        students = Student.objects.filter(group__in=[pk])
        serializer_student = StudentSerializer(students, many=True)
        attendance = Attendance.objects.filter(group=pk).order_by('-id')
        serializer_attendance = AttendanceSerializer(attendance, many=True)
        data = {
            "student": serializer_student.data,
            "attendance": serializer_attendance.data
        }
        return Response(data=data)




# room id berilganda usha xonadadi b    ir kunlik qaysi guruhlarga dars bulsa shularni qaytaradi
class RoomTableApi(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        table_id = []
        table = Table.objects.filter(room=pk).order_by('-id')
        for item in table:
            table_id.append(item.id)
        groups = GroupStudent.objects.filter(table__id__in=table_id).order_by('-id')
        serializer = RoomsSerializer(groups, many=True)
        return Response(data=serializer.data)



