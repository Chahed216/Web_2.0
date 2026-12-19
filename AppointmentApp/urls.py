from django.urls import path, re_path

from . import views

urlpatterns = [
    path('', views.ListRdv.as_view(), name='list_rdv'),
    path('detail/<int:pk>/', views.DetailRdvGenerique.as_view(), name='rdv_detail'),
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$",
            views.RdvParStatut, name='rdv_par_statut'),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),
]
