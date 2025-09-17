from django.urls import path

from .views import accueil, expedition, intention, transport, transit, cloture, form_expedition, form_intention, form_transport, form_transit, form_cloture, lire


urlpatterns = [
    path('', accueil, name='accueil'),
    path('lire/', lire, name='lire'),
    path('expedition/', expedition, name="expedition"),
    path('intention/', intention, name="intention"),
    path('transport/', transport, name="transport"),
    path('transit/', transit, name="transit"),
    path('cloture/', cloture, name="cloture"),
    path('form_expedition/', form_expedition, name="form_expedition"),
    path('form_intention/', form_intention, name="form_intention"),
    path('form_transport/', form_transport, name="form_transport"),
    path('form_transit/', form_transit, name="form_transit"),
    path('form_cloture/', form_cloture, name="form_cloture"),
]