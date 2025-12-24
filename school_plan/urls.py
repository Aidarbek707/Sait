from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from api.views import index

schema_view = get_schema_view(
    openapi.Info(
        title="Мектеп планы API",
        default_version='v1',
        description="Мектептеги план жана задачаларды башкаруу API",
        contact=openapi.Contact(email="example@example.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),  # APIге бардык эндпойнттор
    path('', index, name='index'),       # башкы бет
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]
