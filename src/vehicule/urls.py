from django.urls import path
from .views import voyage, new_voyage, cloture_voyage, vehicule, ajout_vehicule, entretien, new_entretien


urlpatterns = [
    path('voyage/', voyage, name='voyage'),
    path('new_voyage/', new_voyage, name='new_voyage'),
    path('cloture_voyage/', cloture_voyage, name='cloture_voyage'),
    path('vehicule/', vehicule, name='vehicule'),
    path('ajout_vehicule/', ajout_vehicule, name='ajout_vehicule'),
    path('entretien/', entretien, name='entretien'),
    path('new_entretien/', new_entretien, name='new_entretien'),
]