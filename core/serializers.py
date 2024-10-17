from django.contrib.auth.models import User
from django.db.models import Avg

from rest_framework import serializers
from core.models import *   

class PetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Pet
        fields = ['id', 'name', 'owner', 'species', 'breed', 'birth', 'created']
        read_only_fields = ['owner']

class SittingRequestSerializer(serializers.ModelSerializer):
    type = serializers.CharField(source='service_type')

    class Meta:
        model = SittingRequest
        fields = ['id', 'description', 'type', 'state', 'start', 'end', 'client', 'provider', 'created']
        read_only_fields = ['client', 'provider', 'client', 'created']


class ProfileSerializer(serializers.ModelSerializer):
    firstName = serializers.CharField(source='first_name')
    lastName = serializers.CharField(source='last_name')
    phone = serializers.CharField(source='phone_number')
    class Meta:
        model = Profile
        fields = ['id', 'firstName', 'lastName', 'phone', 'city', 'email', 'address']


class ReviewSerializer(serializers.ModelSerializer):

    class Meta:
        model = Review
        fields = ['id', 'reviewer', 'reviewee', 'request', 'rating', 'review']
        read_only_fields = ['reviewer']

class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer(read_only=True)
    reviews = ReviewSerializer(many=True)

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Profile.objects.create(user=user)
        return user

    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'profile', 'reviews']
        extra_kwargs = {'password': {'write_only': True}}



class ApplicationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Application
        fields = ['id', 'request', 'provider', 'message', 'price', 'state', 'created']
        read_only_fields = ['provider', 'created']

class ApplicationDetailSerializer(serializers.ModelSerializer):
    provider = UserSerializer()

    class Meta:
        model = Application
        fields = ['id', 'request', 'provider', 'message', 'price', 'state', 'created']
        read_only_fields = ['provider', 'created']

class RequestDetailSerializer(serializers.ModelSerializer):
    applications = ApplicationDetailSerializer(many=True, read_only=True)
    type = serializers.CharField(source='service_type')

    class Meta:
        model = SittingRequest
        fields = ['id', 'description', 'type', 'state', 'start', 'end', 'client', 'provider', 'created', 'applications']

class JobSerializer(serializers.ModelSerializer):
    type = serializers.CharField(source='service_type')
    client = UserSerializer()

    class Meta:
        model = SittingRequest
        fields = ['id', 'description', 'type', 'state', 'start', 'end', 'client', 'provider', 'created']
