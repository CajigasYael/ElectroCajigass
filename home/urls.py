from django.urls import path
from . import views
urlpatterns = [     #lista de rutas (urls), cada ruta es un path, cada path tiene una vista (views.index) y un nombre (home)
    		path('', views.index, name='home'),    
    		path('contacto/', views.contacto, name='contacto'),
]