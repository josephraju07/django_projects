"""testapi URL Configuration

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
from patApp import views
from patApp.admin import admin_site
#from rest_framework.routers import DefaultRouter
#from rest_framework.authtoken.views import obtain_auth_token

#router=DefaultRouter()
#router.register('patient_details',views.PatViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    #path('',include(router.urls)),
    path('patients/pat_get',views.pat_get_details.as_view()),
    path('patients/pat_get_all',views.pat_get_all_details.as_view()),
    path('patients?civil_id=<int:pk>',views.pat_details.as_view()),
    path('patients/pat_post',views.pat_post.as_view()),
    #path('patients_api_get/',views.pat_recieve_get.as_view()),
    path('patients_api_get/',views.pat_recieve_get.as_view()),
    path('patients_api_post/',views.pat_recieve.as_view()),
    path('patients_post_userauth/',views.pat_details_auth.as_view()),
    path('patients_post_adminauth/<int:pk>',views.pat_details_adminauth.as_view()),
    path('',include('rest_framework.urls'))
    #path('patients_filter/<int:pk>',views.pat_filters.as_view()),
    #path('api-token-auth/',obtain_auth_token,name="api_token_auth")
]
