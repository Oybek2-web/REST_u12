# views.py
from django.contrib.auth import authenticate, login, logout
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated


from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from accounts.utils import create_access_token, create_refresh_token, decode_token

from accounts.utils import create_jwt_token


class LoginWithJWT(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        print(username)

        user = authenticate(username=username, password=password)
        acsess = create_access_token(user.id)
        refresh = create_refresh_token(user.id)

        return Response({
            'access': access,
            'refresh': refresh
        })

        # print(user,user.username)

        # if user:
        #     token = create_jwt_token(user)
        #     return Response({'token': token})
        # return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

# Login va Logout view'larini yaratish (login, logout, authenticate dan foydalanib)
class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        user = authenticate(username=request.data.get('username'), password=request.data.get('password'))
        if user:
            login(request, user)
            return Response({"detail": "Muvaffaqiyatli login."}, status=status.HTTP_200_OK)
        return Response({"detail": "Xato login/parol."}, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        logout(request)
        return Response({"detail": "Tizimdan chiqildi."}, status=status.HTTP_200_OK)


class RefreshTokenView(APIView):
    def post(self, request):
        refresh_tokin = request.data.get('refresh')
        if not refresh_tokin:
            return Response({'error': 'Refresh tokin kerak'}, status=400)

        try:
            payload = decode_token(refresh_tokin)
            if payload['type'] != 'refresh':
                raise jwt.InvalidTokenError
        except jwt.ExpiredSignatureError:
            return Response({'error': 'Token expired'}, status=401)
        except jwt.InvalidTokenError:
            return Response({'error': 'Invalid token'}, status=401)

        new_access = create_access_token(payload['user_id'])
        return Response({'new_access': new_access})