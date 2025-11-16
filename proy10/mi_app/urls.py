from django.urls import path
from . import views

urlpatterns = [
    # CRUD de Productos
    path('productos/create/', views.producto_create, name='producto_create'),
    path('productos/', views.productos_list, name='productos_list'),
    path('productos/<int:id>/edit/', views.productos_update, name='productos_update'),
    path('productos/<int:id>/delete/', views.productos_delete, name='productos_delete'),
    #api Productos
    path('api/productos',views.productos_api, name='productos_api'),
    path('api/productos/<int:id>/',views.productos_api, name='producto_api'),

]