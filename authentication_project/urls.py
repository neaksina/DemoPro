# authentication_project/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),   #This is the default admin path in the Django project Adminstator
    path('api/', include('users.urls')),  # Include the users app's URLs under a new 'api' path
]