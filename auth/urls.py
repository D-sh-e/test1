from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls', namespace='main')),
    path('api/', include('api.urls', namespace='api')),

] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

