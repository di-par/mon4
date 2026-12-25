"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.http.response import HttpResponse


def hello_world(r):
    return HttpResponse("<h1>Hello world!</h1>")


def test(r):
    return HttpResponse("<h2>TEST</h2>")

def hw1(r):
    return HttpResponse("hw1")

def hw1_1(r):
    return HttpResponse("<h1>HW1 ready!</h1>")


urlpatterns = [
    path('admin/', admin.site.urls),
    path("hello/", hello_world),
    path("test/", test),
    path("hw1/", hw1),
    path("hw1_1/", hw1_1)
]
