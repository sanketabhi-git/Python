"""
URL configuration for django11 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include

import about
from Home.views import home, create_account,deposit,withdraw,check_balance,transfer_money

urlpatterns = [
    path("", home, name="home"),

    path("admin/", admin.site.urls),
    path("about/", about, name="about"),  # Maps '/about/' to the 'about' view
    path("create_check/", home.create_and_check, name="create_check"),
]
