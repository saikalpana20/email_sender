from django.contrib import admin
from django.urls import path, include


# email_sender/urls.py
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('mailer.urls')),  # Here, you're routing ALL traffic to the mailer app
]