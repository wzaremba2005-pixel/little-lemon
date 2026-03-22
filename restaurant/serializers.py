from rest_framework import serializers
from .models import Menu, Booking
from django.contrib.auth.models import User

# Serializer dla Menu
class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = '__all__'

# Serializer dla Booking
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

# Serializer dla User (potrzebny do Djosera/Auth)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'username', 'email', 'groups']