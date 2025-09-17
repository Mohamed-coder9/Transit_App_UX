from django.urls import path
from .views import depense, form_depense, depense_detail

urlpatterns = [
    path('depense/', depense, name="depense"),
    path('form_depense/', form_depense, name="form_depense"),
    path('depense_detail/', depense_detail, name="depense_detail"),
]