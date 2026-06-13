from django.urls import path
from . import views # Importa el archivo views.py que está en esta misma carpeta

urlpatterns = [
    # Si la URL está vacía, llama a la función 'inicio' de las vistas
    path('', views.inicio, name='inicio'),
    
    # Si la URL es saludo/algo/, llama a 'saludo' pasando el nombre como texto
    path('saludo/<str:nombre>/', views.saludo, name='saludo'),
    
    # ----------------------------------------------------
    # 👇 ACÁ AGREGÁS TU LÍNEA NUEVA PARA EL DESAFÍO 👇
    # ----------------------------------------------------
    
    # Si el usuario escribe /alumnos/ en el navegador, llamamos a la función 'alumnos' de views.py
    path('alumnos/', views.alumnos, name='alumnos'),
]