from rest_framework import serializers
from ..models.model_attendance import  *

class AttendanceLevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceLeve1
        fields = '__all__'

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['leve1','absent_students','group']