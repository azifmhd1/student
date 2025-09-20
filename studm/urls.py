from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),   # 👈 include students app urls
    path('api/', include('students.urls')),  # all APIs under /api/
]
