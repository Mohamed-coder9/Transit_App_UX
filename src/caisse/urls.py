from django.urls import path
from .views import caisse, session, caisse_form

urlpatterns = [
    path('caisse/', caisse, name='caisse'),
    path('session/', session, name='session'),
    path('caisse_form/', caisse_form, name='caisse_form'),
]