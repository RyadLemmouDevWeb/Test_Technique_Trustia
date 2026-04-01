from django.urls import path
from django.views.generic import RedirectView  
from . import views

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='produit_list', permanent=False), name='home'),
    
    path('produits/', views.ProduitListView.as_view(), name='produit_list'),
    path('produits/nouveau/', views.ProduitCreateView.as_view(), name='produit_create'),
    path('produits/<int:pk>/modifier/', views.ProduitUpdateView.as_view(), name='produit_update'),
    path('produits/<int:pk>/supprimer/', views.ProduitDeleteView.as_view(), name='produit_delete'),
    
    path('factures/', views.FactureListView.as_view(), name='facture_list'),
    path('factures/nouvelle/', views.FactureCreateView.as_view(), name='facture_create'),
    path('factures/<int:pk>/', views.FactureDetailView.as_view(), name='facture_detail'),
]