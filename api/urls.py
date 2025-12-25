from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TeacherViewSet,
    SubjectViewSet,
    SchoolClassViewSet,
    TaskViewSet,
    tasks_by_teacher,
    ApiRootView,
)

router = DefaultRouter()
router.register('teachers', TeacherViewSet)
router.register('subjects', SubjectViewSet)
router.register('schoolclasses', SchoolClassViewSet)
router.register('tasks', TaskViewSet)

urlpatterns = [
    path('', ApiRootView.as_view(), name='api-root'),
    path('', include(router.urls)),
    path('tasks_by_teacher/<int:teacher_id>/', tasks_by_teacher, name='tasks-by-teacher'),
]
