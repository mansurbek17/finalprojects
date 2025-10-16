from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from ..models.model_attendance import *
from ..models.model_student import *
from ..models.auth_users import *

from ..serializers.serializer_attendance import *
from drf_yasg.utils import swagger_auto_schema
from ..add_permission import TeacherPermission


class AttendanceView(APIView):
    # permission_classes = [TeacherPermission]  # faqat o‘qituvchi kiritadi

    @swagger_auto_schema(request_body=AttendanceSerializer)
    def post(self, request):
        print(request.data)
        user = request.user
        group_id = request.data.get("group")
        level_id = request.data.get("leve1")
        student_ids = request.data.get("absent_students", [])

        # Malumotlar tekshiruvi
        if not group_id or not level_id or not student_ids:
            return Response(
                {"error": "group, level, student kerak"},
                status=status.HTTP_400_BAD_REQUEST  
            )

        # Group va Levelni tekshirish
        try:
            group = GroupStudent.objects.get(pk=group_id)
            leve1 = AttendanceLeve1.objects.get(pk=level_id)
        except (GroupStudent.DoesNotExist, AttendanceLeve1.DoesNotExist):
            return Response({"error": "Group yoki Level topilmadi"}, status=404)

        # Attendance yaratamiz (studentsiz)
        attendance = Attendance.objects.create(
            group=group,
            leve1=leve1
        )

        # Studentlarni ManyToManyField orqali biriktiramiz
        attendance.absent_students.set(student_ids)

        # serialize qilamiz
        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class AttendanceLevelView(APIView):
    # permission_classes = [permissions.TeacherPermission]  # faqat login bo‘lgan userlar
    # 🔹 GET — barcha yoki bitta (id bo‘lsa)
    def get(self, request, pk=None):
        if pk:
            try:
                level = AttendanceLeve1.objects.get(pk=pk)
                serializer = AttendanceLevelSerializer(level)
                return Response(serializer.data)
            except AttendanceLeve1.DoesNotExist:
                return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        levels = AttendanceLeve1.objects.all()
        serializer = AttendanceLevelSerializer(levels, many=True)
        return Response(serializer.data)

    # 🔹 POST — yangi level yaratish (masalan: “O‘qiyapti”)
    @swagger_auto_schema(request_body=AttendanceLevelSerializer)
    def post(self, request):
        serializer = AttendanceLevelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # 🔹 PUT — mavjud levelni yangilash
    def put(self, request, pk):
        try:
            level = AttendanceLeve1.objects.get(pk=pk)
        except AttendanceLeve1.DoesNotExist:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = AttendanceLevelSerializer(level, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # 🔹 DELETE — levelni o‘chirish
    def delete(self, request, pk):
        try:
            level = AttendanceLeve1.objects.get(pk=pk)
        except AttendanceLeve1.DoesNotExist:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        level.delete()
        return Response({"message": "Deleted successfully"}, status=status.HTTP_204_NO_CONTENT)