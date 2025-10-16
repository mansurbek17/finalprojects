from drf_yasg.utils import swagger_auto_schema
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from ..models import Teacher
from rest_framework.views import APIView
from ..serializers import *
from ..serializers.serializers_teacher import *
from ..add_permission import TeacherPermission


class TeacherApi(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class CocurseApi(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class DepartmentApi(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class TestApi(APIView):
    permission_classes = [IsAuthenticated, TeacherPermission]

    @swagger_auto_schema(request_body=TeacherPostSerializer)
    def post(self, request):
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(data={"success": True, "data": serializer.data})

        return Response(data={"success": False, "errors": serializer.errors})