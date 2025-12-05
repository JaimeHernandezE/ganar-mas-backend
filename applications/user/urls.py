from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserProfileViewSet,
    RegisterViewSet
)

router = DefaultRouter()
router.register(r'profile', UserProfileViewSet, basename='profile')
router.register(r'auth/register', RegisterViewSet, basename='register')

urlpatterns = [
    path('', include(router.urls)),
]

