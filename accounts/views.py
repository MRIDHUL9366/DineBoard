from django.conf import settings
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.contrib.auth import get_user_model
from .serializers import UserSerializer, RegisterSerializer

User = get_user_model()

class CookieTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        if response.status_code == 200:
            access_token = response.data.get('access')
            refresh_token = response.data.get('refresh')
            
            # Set HttpOnly cookies
            response.set_cookie(
                settings.JWT_AUTH_COOKIE,
                access_token,
                httponly=settings.JWT_AUTH_COOKIE_HTTPONLY,
                secure=settings.JWT_AUTH_COOKIE_SECURE,
                samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
                path=settings.JWT_AUTH_COOKIE_PATH
            )
            response.set_cookie(
                settings.JWT_AUTH_REFRESH_COOKIE,
                refresh_token,
                httponly=settings.JWT_AUTH_COOKIE_HTTPONLY,
                secure=settings.JWT_AUTH_COOKIE_SECURE,
                samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
                path=settings.JWT_AUTH_COOKIE_PATH
            )
            
            # Get user info and clean up body
            username = request.data.get('username')
            try:
                user = User.objects.get(username=username)
                serializer = UserSerializer(user)
                response.data = {
                    'user': serializer.data,
                    'message': 'Logged in successfully'
                }
            except User.DoesNotExist:
                pass
        return response

class CookieTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        # Extract refresh token from cookie
        refresh_token = request.COOKIES.get(settings.JWT_AUTH_REFRESH_COOKIE)
        if not refresh_token:
            return Response(
                {"detail": "Refresh token not found in cookies."},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        # Inject token into request data
        request.data['refresh'] = refresh_token
        
        response = super().post(request, *args, **kwargs)
        if response.status_code == 200:
            access_token = response.data.get('access')
            response.set_cookie(
                settings.JWT_AUTH_COOKIE,
                access_token,
                httponly=settings.JWT_AUTH_COOKIE_HTTPONLY,
                secure=settings.JWT_AUTH_COOKIE_SECURE,
                samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
                path=settings.JWT_AUTH_COOKIE_PATH
            )
            
            new_refresh_token = response.data.get('refresh')
            if new_refresh_token:
                response.set_cookie(
                    settings.JWT_AUTH_REFRESH_COOKIE,
                    new_refresh_token,
                    httponly=settings.JWT_AUTH_COOKIE_HTTPONLY,
                    secure=settings.JWT_AUTH_COOKIE_SECURE,
                    samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
                    path=settings.JWT_AUTH_COOKIE_PATH
                )
            
            response.data = {
                'message': 'Token refreshed successfully'
            }
        return response

class CookieTokenClearView(APIView):
    permission_classes = (permissions.AllowAny,)
    def post(self, request, *args, **kwargs):
        response = Response({'message': 'Logged out successfully'}, status=status.HTTP_200_OK)
        response.delete_cookie(settings.JWT_AUTH_COOKIE, path=settings.JWT_AUTH_COOKIE_PATH)
        response.delete_cookie(settings.JWT_AUTH_REFRESH_COOKIE, path=settings.JWT_AUTH_COOKIE_PATH)
        return response

class CurrentUserView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

class RegisterView(APIView):
    permission_classes = (permissions.AllowAny,)
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
