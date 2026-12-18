from django.contrib import admin
from django.http import HttpResponse
from django.urls import include, path

admin.site.site_header = 'Учебный журнал'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('healthz/', lambda request: HttpResponse('ok')),
    path('users/', include('users.urls')),
    path('', include('learning_logs.urls')),
]
