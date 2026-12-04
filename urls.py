from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    
    path('catalogo/', views.catalogo, name='catalogo'),
    path('solicitar/', views.criar_solicitacao, name='criar_solicitacao'),
    path('meus-pedidos/', views.meus_pedidos, name='meus_pedidos'),
    
    path('materiais/', views.lista_materiais, name='lista_materiais'),
    path('materiais/novo/', views.material_form, name='material_form'),
    path('materiais/editar/<int:pk>/', views.material_form, name='material_edit'),
    path('materiais/entrada/<int:pk>/', views.registrar_entrada, name='registrar_entrada'),
    
    path('solicitantes/', views.lista_solicitantes, name='lista_solicitantes'),
    path('solicitantes/novo/', views.solicitante_form, name='solicitante_form'),
    
    path('pedidos-pendentes/', views.pedidos_pendentes, name='pedidos_pendentes'),
    path('pedidos-pendentes/atender/<int:pk>/', views.atender_pedido, name='atender_pedido'),
    path('pedidos-pendentes/recusar/<int:pk>/', views.recusar_pedido, name='recusar_pedido'),
]
