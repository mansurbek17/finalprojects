from rest_framework import serializers
from ..models import *

class StudentSerializerMOCK(serializers.ModelSerializer):
    year = serializers.StringRelatedField()


class DataSerializerMOCK(serializers.ModelSerializer):
    date1 = serializers.DateField()
    date2 = serializers.DateField()



