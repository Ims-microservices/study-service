
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AssignmentViewSet, TestViewSet, MaterialViewSet

router = DefaultRouter()

router.register(r'assignments', AssignmentViewSet)
router.register(r'tests', TestViewSet)
router.register(r'materials', MaterialViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
