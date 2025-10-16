from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from ..models import *
from rest_framework import viewsets, status
from ..serializers.serializer_email import *
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from django.core.mail import send_mail
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.cache import cache
from django.conf import settings
from ..serializers.serializers_student import *
from ..add_permission import *
from ..serializers.serializers_teacher import *
import random
import string
from django.contrib.auth import authenticate, login




def generate_temp_password(length=8):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for i in range(length))



class UserViewSet(viewsets.ModelViewSet):

    queryset = User.objects.all()
    serializer_class = UserSerializer

    # ruxsatlarni moslab olishingiz mumkin
    def get_permissions(self):
        if self.action in ["list", "retrieve"]:   # faqat ko‘rish uchun hamma kirishi mumkin
            return [AllowAny()]
        return [IsAuthenticated()]               # create, update, delete uchun faqat login bo‘lganlar


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }

class AdminCreateStudent(APIView):
    # permission_classes = [IsAuthenticated]
    @swagger_auto_schema(request_body=StudentSerializer)
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        # 🔑 Vaqtinchalik parol yaratish
        temp_password = generate_temp_password()

        if User.objects.filter(email=data["email"]).exists():
            return Response({"error": "Bu email allaqachon ro‘yxatdan o‘tgan"}, status=status.HTTP_400_BAD_REQUEST)
        # 🔑 Student uchun user yaratish
        user = User.objects.create_user(
            email=data["email"],
            password=temp_password,
            is_student=True,
            is_active=False
        )

        # 🔑 Student modelini ham bog‘lash
        student = Student.objects.create(
            user=user,
            username=data["username"],
            phone=data["phone"],
            age=data["age"],
            email=data["email"],
            descriptions=data.get("descriptions", "")
        )

        # 🔑 Emailga login + parol yuborish
        send_mail(
            "Student Account Created",
            f"Assalomu alaykum {student.username},\n\n"
            f"Siz uchun account yaratildi.\n"
            f"Login: {student.email}\n"
            f"Parol: {temp_password}\n\n"
            "Iltimos, tizimga kirgach parolni yangilang.",
            settings.DEFAULT_FROM_EMAIL,  # DEFAULT_FROM_EMAIL ishlaydi
            [student.email],
        )

        return Response({"message": "Student yaratildi va email yuborildi"}, status=201)


class ChangePassword(APIView):

    @swagger_auto_schema(request_body=ChangePasswordSerializer)
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = User.objects.get(email=request.data["email"])

        # 1) is_verified mavjudligini va True ekanligini tekshirish
        if not getattr(user, "is_verified", False):
            return Response({"error": "Email tasdiqlanmagan"}, status=status.HTTP_403_FORBIDDEN)

        # 2) eski parolni tekshirish
        old = serializer.validated_data["old_password"]
        if not user.check_password(old):
            return Response({"error": "Old password incorrect"}, status=status.HTTP_400_BAD_REQUEST)

        # 3) yangi parolni o'rnatish
        user.set_password(serializer.validated_data["new_password"])
        user.save()

        return Response({"success": True, "message": "Password changed successfully"}, status=status.HTTP_200_OK)
    
class Login(APIView):
    @swagger_auto_schema(request_body=LoginSerializer)
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get("email")
        password = serializer.validated_data.get("password")

        # foydalanuvchini email + parol bilan tekshirish
        user = authenticate(request, username=email, password=password)

        if user is None:
            return Response(
                {"error": "Email yoki parol xato!"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not user.is_active:
            return Response(
                {"error": "Your account is disabled!"},
                status=status.HTTP_403_FORBIDDEN
            )

        token = get_tokens_for_user(user)

        # ✅ Foydalanuvchi roli aniq aniqlanadi
        if Teacher.objects.filter(user=user).exists():
            role = "teacher"
        elif Student.objects.filter(user=user).exists():
            role = "student"
        else:
            role = "admin"

        return Response({
            "token": token,
            "role": role
        }, status=status.HTTP_200_OK)

class SendOTPView(APIView):
    @swagger_auto_schema(request_body=SentEmailSerializer)
    def post(self, request):
        serializer = SentEmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get("email")
        if not email:
            return Response({"error": "Email kiritilishi kerak"}, status=400)

        # OTP generatsiya qilish (cache orqali)
        import random
        from django.core.cache import cache
        from django.conf import settings
        from django.core.mail import send_mail

        otp = random.randint(100000, 999999)  # 6 xonali kod
        cache.set(f"otp_{email}", otp, timeout=300)  # 5 minut

        subject = "Sizning OTP kodingiz"
        message = f"Sizning tasdiqlash kodingiz: {otp}. Bu kod 5 daqiqa davomida amal qiladi."
        from_email = settings.DEFAULT_FROM_EMAIL
        recipient_list = [email]

        send_mail(subject, message, from_email, recipient_list)

        return Response({"message": "OTP email orqali yuborildi"}, status=200)


class VerifyOTP(APIView):
    @swagger_auto_schema(request_body=VerifyOTPSerializer)
    def post(self, request):
        email = request.data.get("email")
        otp = request.data.get("otp")

        cached_otp = cache.get(f"otp_{email}")
        if cached_otp and str(cached_otp) == str(otp):
            # Foydalanuvchini topamiz
            user = get_object_or_404(User, email=email)
            user.is_verified = True
            user.is_active = True  # modelga is_active qo‘shib qo‘y
            user.save()

            # Cachenidagisini o‘chirib tashlaymiz
            cache.delete(f"otp_{email}")

            return Response({"success": True, "message": "Email verified successfully!"}, status=status.HTTP_200_OK)

        return Response({"success": False, "message": "Invalid or expired OTP"}, status=status.HTTP_400_BAD_REQUEST)

class TeacherApi(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class CourseApi(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class DepartmentApi(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class TestApi(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(request_body=TeacherPostSerializer)
    def post(self, request):
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(data={"success": True, "data": serializer.data})

        return Response(data={"success": False, "errors": serializer.errors})