from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from ..models.model_about import *
from ..serializers.about import *
from rest_framework import viewsets

class AboutApi(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = About.objects.all()
    serializers_class = AboutSerializer

class ServesApi(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Serves.objects.all()
    serializer_class = ServesSerializer
