from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TeacherViewSet,
    SubjectViewSet,
    SchoolClassViewSet,
    TaskViewSet,
    index,
    tasks_by_teacher
)

router = DefaultRouter()
router.register(r'teachers', TeacherViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'schoolclasses', SchoolClassViewSet)
router.register(r'tasks', TaskViewSet)


urlpatterns = [
    path('', index, name='index'),
    path('api/', include(router.urls)),
    path('api/tasks_by_teacher/<int:teacher_id>/', tasks_by_teacher, name='tasks-by-teacher'),
]
