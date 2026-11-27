from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from drf_spectacular.utils import extend_schema
from drf_spectacular.types import OpenApiTypes
from .models import CustomUser, EmailConfirmationToken
from .serializers import RegisterSerializer, LoginSerializer, LogoutSerializer
from .serializers import ChangePasswordSerializer
from .helpers import send_confirmation_email


@extend_schema(request=RegisterSerializer, responses=OpenApiTypes.OBJECT)
@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    token = EmailConfirmationToken.objects.create(user=user)
    send_confirmation_email(token)
    return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)


@extend_schema(responses=OpenApiTypes.OBJECT)
@api_view(['GET'])
@permission_classes([AllowAny])
def confirm_email_view(request, token):
    token = get_object_or_404(EmailConfirmationToken, token=token)
    token.user.is_active = True
    token.user.save()
    token.delete()
    return Response({'message': 'Email confirmed'})


@extend_schema(request=LoginSerializer, responses=OpenApiTypes.OBJECT)
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']

    user = CustomUser.objects.filter(email=email).first()
    if user and not user.is_active and user.check_password(password):
        return Response({'error': 'Confirm your email'}, status=status.HTTP_403_FORBIDDEN)

    user = authenticate(request, email=email, password=password)
    if not user:
        return Response({'error': 'Invalid credential'}, status=status.HTTP_401_UNAUTHORIZED)

    refresh = RefreshToken.for_user(user)
    return Response({'refresh': str(refresh), 'access': str(refresh.access_token)})


@extend_schema(request=LogoutSerializer, responses=OpenApiTypes.OBJECT)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    try:
        token = RefreshToken(request.data.get('refresh'))
        token.blacklist()
    except TokenError:
        return Response({'error': 'invalid token'}, status=status.HTTP_400_BAD_REQUEST)
    return Response({'message': 'Loggout'})


@extend_schema(request=ChangePasswordSerializer, responses=OpenApiTypes.OBJECT)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password_view(request):
    serializer = ChangePasswordSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = request.user

    if not user.check_password(serializer.validated_data['old_password']):
        return Response({'error': 'Old password is wrong'}, status=status.HTTP_400_BAD_REQUEST)

    user.set_password(serializer.validated_data['new_password'])
    user.save()
    return Response({'message': 'Password changed'})
