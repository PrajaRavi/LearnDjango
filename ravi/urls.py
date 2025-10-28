from django.contrib import admin
from django.urls import path
from .views import index,help

urlpatterns = [
    path("",index,name="ravi|Home page"),
    path("help/",help,name="ravi|Help page")
]
