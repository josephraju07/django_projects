"""cbvSerailizers URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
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
from django.urls import path,include
from cbvApp.views import *
from cbvAppnew.views import *
from rest_framework.routers import DefaultRouter

"""
router=DefaultRouter()
router.register('test',views.TestviewSet)

urlpatterns = [
    path('', include(router.urls)),

]

"""

urlpatterns = [
    path('admin/', admin.site.urls),
    path('testall/',views.Test_list.as_view()),
    path('testpost/',views.Test_post.as_view()),
    path('test_one/<int:pk>',views.Test_details.as_view())
]
