"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from flask import views


from trainee.views import (
    TraineeUpdateView,
    trainee_list,
    add_trainee,
    trainee_detail,
    
)
from trainee.views import TraineeDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',trainee_list,name='trainee_list'),
    path('add/',add_trainee,name='add_trainee'),
   path('detail/<int:id>/', trainee_detail, name='detail'),


path('update/<int:pk>/', TraineeUpdateView.as_view(), name='update_trainee'),
    path('delete/<int:pk>/', TraineeDeleteView.as_view(), name='delete_trainee'),
    
]
