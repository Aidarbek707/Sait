from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from .models import Teacher, Subject, SchoolClass, Task
from .serializers import (
    TeacherSerializer,
    SubjectSerializer,
    SchoolClassSerializer,
    TaskSerializer
)

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

class SchoolClassViewSet(viewsets.ModelViewSet):
    queryset = SchoolClass.objects.all()
    serializer_class = SchoolClassSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

# Фронтендке барак
def index(request):
    tasks = Task.objects.all()
    return render(request, 'index.html', {'tasks': tasks})

# Custom API: teacher боюнча taskтер
@api_view(['GET'])
def tasks_by_teacher(request, teacher_id):
    tasks = Task.objects.filter(teacher_id=teacher_id)
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)
