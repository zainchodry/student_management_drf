from django.urls import path
from . views import *
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'departments', DepartmentView, basename = 'departments')
router.register(r'learningskills', LearningView, basename = 'learningskills')
router.register(r'students', StudentView, basename = 'students')

urlpatterns = router.urls


