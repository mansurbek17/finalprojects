from drf_yasg.utils import swagger_auto_schema
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from ..models.model_about import *
from ..models.model_staff import *
from app.models.news_data import *
from ..serializers.about import *
from ..serializers.serializer_news import *
from ..serializers.serializer_staff import *


class FotosAPI(ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = NewsFotos.objects.all()
    serializer_class = FotoSerializer
    pagination_class = PageNumberPagination

class NewsViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = News.objects.all()
    serializer_class = NewsSerializer
    pagination_class = PageNumberPagination

class NewsGetView(APIView):
    def get(self, request):
        news = News.objects.all()
        serializer = NewsGETSerializer(news, many=True)
        return Response(serializer.data)

class NewsCountView(APIView):
    @swagger_auto_schema(request_body=NewCountSerializer)
    def post(self, request):
        try:
            new_id = request.data['id']
            new = News.objects.get(id=new_id)
            new.count += 1
            new.save()
            return Response(data={"new": "count +1"})
        except Exception as e:
            return Response(data={"error": e})
