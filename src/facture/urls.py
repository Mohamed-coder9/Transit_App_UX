from django.urls import path
from .views import facture, facture_list

urlpatterns = [
    path('facture/', facture, name='facture'),
    path('facture_list/', facture_list, name='facture_list'),
]