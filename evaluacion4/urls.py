"""
URL configuration for evaluacion4 project.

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
from alumnos_app import views as alumnos_views
from login_app import views as login_views

urlpatterns = [
    path('admin', admin.site.urls),
    path('login', login_views.login),
    path('logout', login_views.logout),
    path('alumnos/crear', alumnos_views.crear_alumno),
    path('alumnos', alumnos_views.listar_alumnos),
    path('alumnos/modificar/<int:id>', alumnos_views.modificar_alumnos),
    path('alumnos/eliminar/<int:id>', alumnos_views.eliminar_alumno),
]
