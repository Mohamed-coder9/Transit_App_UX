from django.shortcuts import render

# Create your views here.

def voyage(request):
    return render(request, 'vehicule/voyage.html')


def new_voyage(request):
    return render(request, 'vehicule/new_voyage.html')


def cloture_voyage(request):
    return render(request, 'vehicule/cloture_voyage.html')



def vehicule(request):
    return render(request, 'vehicule/vehicule.html')


def ajout_vehicule(request):
    return render(request, 'vehicule/ajout_vehicule.html')


def entretien(request):
    return render(request, 'vehicule/entretien.html')

def new_entretien(request):
    return render(request, 'vehicule/new_entretien.html')
