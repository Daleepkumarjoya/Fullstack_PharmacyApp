from rest_framework import serializers
from .models import Product,OrderList
from django.contrib.auth.models import User



class ProductSerializer(serializers.ModelSerializer):
    product_id = serializers.ReadOnlyField()
    class Meta:
        model = Product
        fields = '__all__'


class OrderListSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = OrderList
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','username','email')

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','username','email','password')

    def create(self,validated_data):
        user = User.objects.create_user(
            validated_data['username'],
            validated_data['email'],
            validated_data['password'],
        )
        return user

class LoginSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required=True)

    class Meta:
        model = User
        fields = ('username','password')


