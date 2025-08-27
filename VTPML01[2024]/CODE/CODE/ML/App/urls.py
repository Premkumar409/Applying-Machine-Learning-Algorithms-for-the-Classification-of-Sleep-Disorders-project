from django.urls import path
from django.contrib import admin
from .views import custom_login
from . import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
   # path('login/', views.login, name='login'),
    path('upload/', views.upload, name='upload'),
    path('login/', custom_login, name='login'),
    path('predection/', views.predection, name='predection'),
    path('abstract/', views.abstract, name='abstract'),
    path('graph/', views.graph, name='graph')

]