from django.shortcuts import render, redirect
from rest_framework import viewsets, permissions
from . models import *
from . serializers import *



class DepartmentView(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [permissions.IsAuthenticated]





class LearningView(viewsets.ModelViewSet):
    queryset = LearningSkills.objects.all()
    serializer_class = LearningSerializer
    permission_classes = [permissions.IsAuthenticated]




class StudentView(viewsets.ModelViewSet):
    queryset = Students.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [permissions.IsAuthenticated]


    def get_queryset(self):
        user = self.request.user
        if user.role in ['teacher', 'admin']:
            return Students.objects.all()
        else:
            return Students.objects.filter(user = user)
        

    def perform_create(self, serializer):
        return serializer.save(user = self.request.user)
    
    