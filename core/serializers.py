from django.contrib.auth.models import User

from rest_framework import serializers
from core.models import *   

class PetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Pet
        fields = ['id', 'name', 'owner', 'species', 'breed', 'birth', 'created']
        read_only_fields = ['owner']

class SittingRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = SittingRequest
        fields = ['id', 'description', 'service_type', 'state', 'start', 'end', 'client', 'provider', 'created']
        read_only_fields = ['client', 'provider', 'client', 'created']


class UserSerializer(serializers.ModelSerializer):

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

    class Meta:
        model = User
        fields = ['id', 'username', 'password']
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

    class Meta:
        model = SittingRequest
        fields = ['id', 'description', 'service_type', 'state', 'start', 'end', 'client', 'provider', 'created', 'applications']