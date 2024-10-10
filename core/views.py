from django.contrib.auth.models import User
#from django.http import HttpResponse
#from django.core.handlers.wsgi import WSGIRequest

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request

from core.models import *
from core.serializers import *


# Pet views
class PetListCreate(generics.ListCreateAPIView):
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer: PetSerializer):
        if serializer.is_valid():
            serializer.save(owner=self.request.user)
        else:
            print(serializer.errors)
    
    def get_queryset(self):
        user = self.request.user
        return Pet.objects.filter(owner=user)

class PetDelete(generics.DestroyAPIView):
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return Pet.objects.filter(owner=user)
    

class PetDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Pet.objects.all()
    serializer_class = PetSerializer
    

# User views
class UserList(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    permission_classes = [IsAdminUser]


class CreateUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]



# SittingRequest views
class ListCreateSittingRequest(generics.ListCreateAPIView):
    serializer_class = SittingRequestSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer: SittingRequestSerializer):
        if serializer.is_valid():
            serializer.save(client=self.request.user)
        else:
            print(serializer.errors)
    
    def get_queryset(self):
        user = self.request.user
        return SittingRequest.objects.filter(client=user)
    
class UserRequestDetail(generics.RetrieveAPIView):
    queryset = SittingRequest.objects.all()
    serializer_class = RequestDetailSerializer
    permission_classes = [IsAuthenticated]

class ListJobs(generics.ListAPIView):
    serializer_class = SittingRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return SittingRequest.objects.exclude(client=user)
    
    
# Application views
    
class ListCreateApplication(generics.ListCreateAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer: ApplicationSerializer):
        if serializer.is_valid():
            serializer.save(provider=self.request.user)
        else:
            print(serializer.errors)

    def get_queryset(self):
        user = self.request.user
        return Application.objects.filter(provider=user)

@api_view(['POST'])
def chooseApplicant(request: Request):
    data = request.data

    req = SittingRequest.objects.get(id=data['request'])
    application = Application.objects.get(id=data['application'])

    if (req.state == REQUEST_STATE.UNASSIGNED and application.state == APPLICATION_STATE.SENT
         and application.request == req and req.client != application.provider):
        req.state = REQUEST_STATE.ASSIGNED
        req.provider = application.provider
        application.state = APPLICATION_STATE.ACCEPTED
        req.save()
        application.save()

        Application.objects.filter(request=req).exclude(id=application.id).update(state=APPLICATION_STATE.REJECTED)
    
    return Response()

# Profile view
class RetrieveUpdateProfile(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return Profile.objects.get(user=self.request.user)