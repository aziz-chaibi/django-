from django.contrib import admin
from django.urls import path
from myfirstapp.views import home

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
]