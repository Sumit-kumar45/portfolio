from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from app.views import home, project_detail, ai_lab

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('lab/', ai_lab, name='ai_lab'),
    path('home/', home, name='home'),
    path('work/<int:project_id>/', project_detail, name='project_detail'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
