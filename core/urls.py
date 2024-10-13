from django.urls import path

from rest_framework.urlpatterns import format_suffix_patterns
from core import views

urlpatterns = [
    path('pets/', views.PetListCreate.as_view(), name='pet-list'),
    path('pets/delete/<int:pk>/', views.PetDelete.as_view(), name='pet-delete'),
    path('users/', views.UserList.as_view()),
    path('requests/', views.ListCreateSittingRequest.as_view()),
    path('requests/<int:pk>/', views.UserRequestDetail.as_view()),
    path('requests/cancel/', views.cancelRequest),
    path('requests/start/', views.startRequest),
    path('requests/complete/', views.compeleteRequest),
    path('jobs/', views.ListJobs.as_view()),
    path('application/', views.ListCreateApplication.as_view()),
    path('application/choose', views.chooseApplicant),
    path('application/reject', views.rejectApplicant),
    path('profile/', views.RetrieveUpdateProfile.as_view()),
    path('review/', views.CreateReview.as_view()),
]

urlpatterns = format_suffix_patterns(urlpatterns)