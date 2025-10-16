from rest_framework import serializers
from ..models import model_about

class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = model_about.About
        fields = '__all__'


class ServesSerializer(serializers.ModelSerializer):
    class Meta:
        model = model_about.Serves
        fields = '__all__'