from rest_framework import viewsets, generics, status
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Product,OrderList
from .serializers import ProductSerializer, OrderListSerializer, RegisterSerializer, LoginSerializer, UserSerializer
from rest_framework.filters import SearchFilter
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.response import Response

# Create your views here.

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [SearchFilter]
    search_fields = ['product_name']


class OrderListViewSet(viewsets.ModelViewSet):
    queryset = OrderList.objects.all()
    serializer_class = OrderListSerializer



class RegisterViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    Response({
        'User':serializer_class,
        'status':status.HTTP_200_OK
    })


class LoginViewSet(generics.GenericAPIView):
    serializer_class = LoginSerializer
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken
            user_serializer = UserSerializer(user)
            return Response({
                'refresh':str(refresh.for_user(user)),
                'accessToken':str(refresh.access_token),
                'msg': 'Login success',
                'User': user_serializer.data,
                'Status' : status.HTTP_200_OK
            },status=status.HTTP_200_OK)
        else:
            return Response({
                'errors': 'User May Not Exist'
            })





















